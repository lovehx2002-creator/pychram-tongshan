hanburger = {
    'teast' : 'spicy',
    'peiliao' : ['zhaji', 'chess', 'shengcai']
}

print(f"you order a {hanburger['teast']} hamburger, the peiliao is as：")

for ingredient in hanburger.values():
    for x in ingredient:
        print(x)


user = {
    '123' : {'xing' : 'zhang',
             'ming' : 'san',
             'address' : 'beijng'
             },
    '456' : {'xing' : 'lisi',
             'ming' : 'sahng',
             'address' : 'shanghai'
             }
}

for key, value in user.items():
    print(key)
    print(f"{value['xing'] + value['ming']} is lived {value['address']}")