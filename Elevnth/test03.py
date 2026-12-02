from pathlib import Path

path = Path("../pi.txt")
try:
    contents = path.read_text(encoding='utf-8')
except FileNotFoundError:
    print("not Found")
else:
    print(contents)
    words = contents.split()
    num = len(words)
    print(f"大约包含{num}个单词")