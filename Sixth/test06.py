alien1 = {'color' : 'green', 'points' : '5'}
alien2 = {'color' : 'yellow', 'points' : '6'}
alien3 = {'color' : 'blue', 'points' : '7'}

aliens = [alien1, alien2, alien3]

for alien in aliens:
    print(alien)
    if 'yellow' == alien['color']:
        print(f"this is {alien} is yellow")

