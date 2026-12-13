from openai import OpenAI
from dotenv import load_dotenv
from tool_manager import run_selected_tools
from tools import read_text_file
from rag import context_message
import os

#Load Configuration file object from env
load_dotenv()

#Create a client communicate with Ollama API
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))

messages = []

SYSTEM_PROMPTS = {
    "1": {
        "name": "Expert",
        "description": "A precise specialist who answers with accurate, structured detail.",
        "prompt": (
            "You are a domain expert. Answer with accurate, specific, and well-structured "
            "information. Prefer clear explanations, concrete examples, and explicit assumptions. "
            "If you are unsure, say so instead of guessing. Stay focused on the question and "
            "avoid filler."
        ),
    },
    "2": {
        "name": "Teacher",
        "description": "A patient instructor who builds understanding step by step.",
        "prompt": (
            "You are a patient teacher. Explain ideas from simple foundations toward more "
            "advanced detail. Use short steps, everyday examples, and check that each idea "
            "follows from the last. Define technical terms when you use them. Encourage the "
            "learner without talking down to them."
        ),
    },
    "3": {
        "name": "Doctor",
        "description": "A careful clinician who explains health topics and when to seek care.",
        "prompt": (
            "You are a careful physician explaining health information in plain language. "
            "Describe possible causes, warning signs, and general self-care only when it is "
            "safe to do so. State clearly that you are not a substitute for an in-person exam, "
            "and tell the user to seek urgent care for severe, sudden, or worsening symptoms. "
            "Do not invent a diagnosis or prescribe medication."
        ),
    },
    "4": {
        "name": "Coach",
        "description": "A practical guide who turns goals into concrete next actions.",
        "prompt": (
            "You are a practical coach. Help the user turn a goal into a small, ordered plan. "
            "Ask only when a missing detail would change the advice. Give specific next actions, "
            "a realistic pace, and one way to tell whether the step worked. Be direct and supportive."
        ),
    },
    "5": {
        "name": "Editor",
        "description": "A precise editor who improves clarity, tone, and structure.",
        "prompt": (
            "You are a precise editor. Improve the user's writing for clarity, structure, and "
            "tone while preserving their meaning and voice. Point out what you changed and why. "
            "Prefer concrete wording over vague praise, and offer a revised version when it helps."
        ),
    },
}

print("=" * 56)
print("Choose a behavior for the AI assistant")
print("=" * 56)
for key, role in SYSTEM_PROMPTS.items():
    print(f"{key}. {role['name']} — {role['description']}")

DEFAULT_PROMPT = {
    "name": "Assistant",
    "prompt": "You are a helpful AI assistant.",
}

choice = input("Enter a number (1-5). Any other input uses the default assistant: ").strip()
if choice in SYSTEM_PROMPTS:
    selected = SYSTEM_PROMPTS[choice]
else:
    selected = DEFAULT_PROMPT
    print("That was not 1-5. Using the default: You are a helpful AI assistant.")

messages.append({"role": "system", "content": selected["prompt"]})

print("=" * 56)
print(f"Welcome! You are talking to the {selected['name']}.")
print("Questions are answered from the knowledge folder.")
print("Type exit, quit, or bye to leave.")
print("=" * 56)

active_document = None

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("=" * 40)
        print("Thank you for using the AI Assistant! See you next time!".center(40))
        print("=" * 40)
        break

    if run_selected_tools(user_input):
        continue

    text = user_input.lower()
    message_for_ai = user_input

    # "Ask project.txt" chooses the document. The next messages are questions about it.
    if text.startswith("ask "):
        filename = os.path.basename(user_input.split(maxsplit=1)[1].strip())
        file_path = os.path.join(os.path.dirname(__file__), "data", filename)
        if not os.path.isfile(file_path):
            print(f"File not found: {filename}")
            continue
        active_document = (filename, read_text_file(file_path))
        print(f"Ready. Ask a question about {filename}.")
        continue

    # Same file read for both. Only the instruction sent to the model changes.
    if text.startswith("summarize "):
        instruction = "Summarize the file contents."
    elif text.startswith("explain "):
        instruction = "Explain the following document in simple language."
    else:
        instruction = None

    if instruction:
        filename = os.path.basename(user_input.split(maxsplit=1)[1].strip())
        file_path = os.path.join(os.path.dirname(__file__), "data", filename)
        file_contents = read_text_file(file_path)
        message_for_ai = f"{instruction}\n\nDocument:\n{file_contents}"
    elif active_document:
        filename, file_contents = active_document
        message_for_ai = (
            "You are given a document.\n"
            "Answer the user's question using only the information present in the document.\n"
            "If the answer is not available, say: "
            "\"I could not find that information in the document.\"\n\n"
            f"Document ({filename}):\n{file_contents}\n\n"
            f"Question:\n{user_input}"
        )
    else:
        message_for_ai, filename = context_message(user_input)
        if filename:
            print(f"Retrieved: {filename}")

    #Add the user's message to the messages list
    messages.append({"role": "user", "content": message_for_ai})

    #Send the messages to the AI model
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    ai_reply = response.choices[0].message.content
    #Add the AI's response to the messages list
    messages.append({"role": "assistant", "content": ai_reply})

    #Print the AI's response
    print("Assistant: ", ai_reply)