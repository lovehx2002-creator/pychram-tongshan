from pathlib import Path

#path = Path('pi_file/pi_1.txt')

#path = Path('../Sixth/pi.txt')

path = Path("pi.txt")
print(type(path))

contests = path.read_text()
print(contests)

lines = contests.splitlines() # 把这个content这个类使用 slitlines（）

print(type(lines))
for line in lines:
    for l in line:
        if l == '0':
            print(line)
    #print(line)

#print(dir(path))
#print(help(path))

pi_string = ''

for line in lines:
    pi_string += line.strip()
print(float(pi_string)* 2**2)