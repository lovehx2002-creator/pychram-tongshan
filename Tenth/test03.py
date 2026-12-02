from pathlib import Path

path = Path('program.txt')

contents = 'i love zx\n'
contents += 'i love hx\n'
contents += 'programing\n'

path.write_text(contents)

path.write_text('meilidshijie')