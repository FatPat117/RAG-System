from tools import get_current_date, get_current_time, get_current_day, roll_dice, generate_password
import re

def normalize_request(text):
    """Lowercase the request and drop punctuation so different phrasings can match."""
    text = text.lower().replace("'", "")
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def contains_phrase(text, phrase):
    return re.search(rf"\b{re.escape(phrase)}\b", text) is not None

def match_any(text, phrases):
    return any(contains_phrase(text, phrase) for phrase in phrases)

DATE_PHRASES = ["current date", "todays date", "today date", "the date", "what date", "date today"]
TIME_PHRASES = ["current time", "the time", "what time", "time is it"]
DAY_PHRASES = ["current day", "day of the week", "what day", "which day", "weekday", "todays day"]
PASSWORD_WORDS = ["password", "passphrase"]
PASSWORD_ACTIONS = ["generate", "create", "make", "give", "new", "need"]

def wants_password(text):
    if not match_any(text, PASSWORD_WORDS):
        return False
    # Only treat it as a tool request when the user is asking for a new password.
    return match_any(text, PASSWORD_ACTIONS)

def wants_dice(text):
    if re.search(r"\b\d*d\d+\b", text):
        return True
    if contains_phrase(text, "dice"):
        return True
    return contains_phrase(text, "die") and contains_phrase(text, "roll")

def parse_password_length(text):
    match = re.search(
        r"\b(\d+)\b(?:\s+\w+){0,3}\s+\b(?:password|passphrase|character|characters)\b",
        text,
    )
    if not match:
        match = re.search(
            r"\b(?:password|passphrase)\b(?:\s+\w+){0,3}\s+\b(\d+)\b",
            text,
        )
    if not match:
        return 12
    return int(match.group(1))

def parse_dice(text):
    sized = re.search(r"\b(\d*)d(\d+)\b", text)
    if sized:
        count = int(sized.group(1) or 1)
        sides = int(sized.group(2))
        return count, sides
    count_match = re.search(r"\b(\d+)\b", text)
    count = int(count_match.group(1)) if count_match else 1
    return count, 6

def run_date(text):
    return f"Date: {get_current_date()}"

def run_time(text):
    return f"Time: {get_current_time()}"

def run_day(text):
    return f"Day: {get_current_day()}"

def run_dice(text):
    count, sides = parse_dice(text)
    rolls = roll_dice(count, sides)
    total = f" (total {sum(rolls)})" if len(rolls) > 1 else ""
    shown = rolls[0] if len(rolls) == 1 else rolls
    return f"Dice: {count}d{sides} -> {shown}{total}"

def run_password(text):
    length = parse_password_length(text)
    return f"Password ({length} characters): {generate_password(length)}"

# Each tool knows how to recognize a request and how to answer it.
TOOLS = [
    {"name": "date", "matches": lambda text: match_any(text, DATE_PHRASES), "run": run_date},
    {"name": "time", "matches": lambda text: match_any(text, TIME_PHRASES), "run": run_time},
    {"name": "day", "matches": lambda text: match_any(text, DAY_PHRASES), "run": run_day},
    {"name": "dice", "matches": wants_dice, "run": run_dice},
    {"name": "password", "matches": wants_password, "run": run_password},
]

def run_selected_tools(user_input):
    """Decide which tools fit this request and run them. Returns False when none do."""
    text = normalize_request(user_input)
    used_tool = False

    for tool in TOOLS:
        if tool["matches"](text):
            print(tool["run"](text))
            used_tool = True

    return used_tool
