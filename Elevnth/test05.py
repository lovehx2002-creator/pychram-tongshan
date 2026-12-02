import json
from pathlib import Path

username = input("请问你的名字：")

path = Path("username.json")
contents = json.dumps(username)
path.write_text(contents)

print(f"我已经记住你的名字了：{username}")