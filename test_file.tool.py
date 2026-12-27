from pathlib import Path
from tools import read_text_file

print(read_text_file(Path(__file__).parent / "knowledge" / "python.txt"))
