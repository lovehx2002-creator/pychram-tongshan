# def get_name(first_name, last_name):
#     full_name = f"{first_name} {last_name}"
#     return full_name.title()
#
# professor = get_name('qinghua', 'zheng')
# print(professor)
#
# def get_name(first_name, last_name, middle_name = ''):
#     '''返回名字标准式'''
#     if middle_name:
#         full_name = f"{first_name} {middle_name} {last_name}"
#     else:
#         full_name = f"{first_name} {last_name}"
#     return full_name.title()
#
# professor = get_name('qinghua', 'zheng')
# print(professor)
#
# professor = get_name('qinghua', 'zheng', 'ouyangshangguan')
# print(professor)


def get_name(first_name, last_name, middle_name = ''):
    '''返回名字标准式'''
    if middle_name:
        full_name = {'first' : first_name, 'middle': middle_name, 'last' : last_name}
    else:
        full_name = f"{first_name} {last_name}"
    return full_name

# name = get_name('qinghua', 'zhegn', 'meili')
name = get_name('qinghua', 'zhegn')
print(name)


def build_person(first, last, age= None):
    person = {'first' : first,
              'last' : last,
              }

    if age:
        person['age'] = age

    return person

person1 = build_person('qinghua', 'zheng', 23)
print(person1)




