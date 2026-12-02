from pathlib import Path
import json

def greet_user():
    path = Path('username.json')

    if path.exists():
        print("该文件存在")

        username = input("请输入用户名：")
        content = path.read_text()

        if username == json.loads(content):
            print("welcome back")
        else:
            print("please register a username")

greet_user()