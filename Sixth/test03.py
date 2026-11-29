favorit_language ={
    'jen' : 'python',
    'sarch' : 'c',
    'edward' : 'rust',
    'phil' : 'python'
}

language = favorit_language['sarch'].title()
print(f"sarch favorite language is {language}")

point = favorit_language.get('jen', 'no point values finded') #第一个参数必须指定，第二个参数不指定，就会返回一个none
print(point)