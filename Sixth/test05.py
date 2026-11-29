favorit_language ={
    'jen' : 'python',
    'sarch' : 'c',
    'edward' : 'rust',
    'phil' : 'python'
}

print(set(favorit_language.values()))

language = {'c', 'pythom', 'python', 'rust', 'c', 'C++'}
print(sorted(language))

print(favorit_language.items())

for ha in favorit_language.items():
    print(ha)

for key in favorit_language: #追求简洁性，如果没有对字典进行操作，打印出来的就是键值列表 在for 循环遍历的时候
    print(key)

for key in favorit_language.keys(): # 追求定义明确性
    print(key)

friends = ['jen', 'phil']

for name,k in favorit_language.items():
    if name in friends:
        print(f"{name} is favorite {k}")

for name in sorted(favorit_language.keys()):
    print(f"{name.title()}\t")