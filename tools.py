from datetime import datetime
import random
import secrets
import string

def get_current_date():
    """Return the current date in the format YYYY-MM-DD"""
    return datetime.now().strftime("%Y-%m-%d")

def get_current_time():
    """Return the current time in the format dd-mm-yyyy:HH:MM:SS"""
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S %p")

def get_current_day():
    """Return the current day of the week"""
    return datetime.now().strftime("%A")

def roll_dice(count=1, sides=6):
    """Roll one or more dice. Defaults to a single six-sided die."""
    count = max(1, min(int(count), 20))
    sides = max(2, min(int(sides), 100))
    return [random.randint(1, sides) for _ in range(count)]

def generate_password(length=12):
    """Generate a random password of the requested length."""
    length = max(4, min(int(length), 64))
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))

def read_text_file(file_path):
    """Read the contents of a text file."""
    try:
        with open(file_path, 'r') as file:
            return file.read()
    except FileNotFoundError:
        return f"File not found: {file_path}"
    except Exception as e:
        return f"Error reading file: {e}"