ranks = ["Ace", "King", "Queen"]
suits = ["Hearts", "Clubs", "Diamonds"]

for rank in ranks:
    for suit in suits:
        print(rank, suit)



ranks = ['Ace', 'King']
suits = ['Hearts', 'Clubs']
for rank in ranks:
  for suit in suits:
    print(rank, suit)
    
    
vehicles = ['car', 'bike']
colors = ['red', 'blue']
for vehicle in vehicles:
  for color in colors:
    print(color, vehicle)
    
    
days = ['Monday', 'Tuesday', 'Wednesday']
tasks = ['Gym', 'Homework', 'Pool']
for day in days:
  for task in tasks:
    print(day, task)
    
'''
Loop luar = for day in days
Loop dalam = for task in tasks
'''
days = ['Monday', 'Wednesday', 'Wednesday']
tasks = ['Gym', 'Homework', 'Pool']

for day in days:
    print(day + ':')
    for task in tasks:
        print(task)
        
        
        
meals = ["Breakfast", "Lunch", "Dinner"]
options = ["Salad", "Sandwich", "Pasta"]

for meal in meals:                     # <-- loop luar
    for option in options:             # <-- loop dalam
        print(meal + ': ' + option)

for i in range(1,3):
  for j in range(2,4):
    print(i, j)


moves = ["Step Turn", "Jazz Hands", "Shuffle"]

for move in moves:            # <-- loop luar
    for i in range(3):        # <-- loop dalam
        print(move)
