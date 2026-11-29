alien = {'color' : 'green', 'points' : 5}

print(alien)

alien['x_position'] = 0
alien['y_position'] = 25
print(alien)

player = {}
player['color'] = 'green'
player['pointer'] = 5
print(player)

player['color'] = 'yellow'
print(player)

alien['speed'] = 'medium'

if alien['speed'] == 'slow':
    speed = 2
elif alien['speed'] == 'medium':
    speed = 3
else:
    speed = 4
print(f"the ailen speed is {speed}")

del alien['points']
print(alien)