from pathlib import Path
import json

# number = {'id' : 123456, "creidt" : 45677}
# path = Path('number.json')
#
# contents = json.dumps(number)
# path.write_text(contents)

path = Path('number.json')
contents1 = path.read_text()
print(type(contents1))

dict = json.loads(contents1)
print(type(dict))
#print(contents1['credit'])