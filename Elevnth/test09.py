from pathlib import Path
import json

def get_sroted_username(path):

    path1 = Path(path)
    if path1.exists():
        print("该文件存在")


        content = path1.read_text()

        return content
    else:
        return None

def greet_user():
    path = Path('username.json')

    username1 = get_sroted_username(path)

    username = input("qingshuruxingming:")

    if username == json.loads(username1):
        print("welcome back")
    else:
        print("please register a username")

get_sroted_username('username.json')
greet_user()