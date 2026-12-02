import json
from pathlib import Path

path = Path('username.json')

contents = path.read_text() #这个里面读取到是json数据结构
print(contents)
oout = json.loads(contents) #把json格式转换为 python的数据格式
print(oout)
