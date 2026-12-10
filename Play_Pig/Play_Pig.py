#PlayPigUpdated.py


"""This program is the game of pig. A player rolls 2 dice and adds their total.
You keep rolling until you get a total over 100, except if you roll a total of
2 (1 and 1), game over. There is a minimum of two players.
You lose if you roll 2 before reaching 100.
You win if you reach 100 before rolling a 2."""


import random


def roll_dice(player_name):    
    
    
    die1 = random.randrange(1, 7)
    die2 = random.randrange(1, 7)
    
    points_earned = die1 + die2
    
    if die1 + die2 != 12:
        print(f"\n{player_name} rolled a {die1} and a {die2}.  Points earned: {points_earned}")

    else:
        points_earned *= 2
        print(f"\n{player_name} rolled a {die1} and a {die2}. Double Sixes! Points earned: {points_earned}")
        
    return points_earned
        





def play_pig(name):
    point_total = []
    
    play_again = ""
    
    player_score = 0
    
    while play_again != "stop" and player_score < 100:    
        points = roll_dice(name)
        
        point_total += [points]
        
        player_score += points
        
        print(f"Your total is {player_score}")

        if player_score >= 100 or points == 2:
            if points == 2:
                print("You rolled a 1 and a 1. You lose!")
                
                return []
            
            print("You reached 100!")
            
            return point_total
        
        
        else:
            play_again = input("Press ENTER to roll or type STOP: ").lower()
            
    return []





#main

print("Welcome to Playpig!")

number_players = 0

while number_players < 2:
    number_players = int(input("How many players? "))
    
    if number_players < 2:
        print("You must have at least 2 players.\n")


players = []

scores = ()

counter = 0




for i in range(number_players):
    players += [input(f"Enter player {i + 1} name: ")]
    
    

for y in players:    
    score = play_pig(players[counter])
    
    scores += (score,)
    
    counter += 1



if len(scores[0]) != 0:
    shortest_list = len(scores[0])
    
    winner = players[0]

    
else:
    shortest_list = 100
    
    winner = 0


winners = []


print("\nRESULTS:")


for x in range(number_players):
    print(f"{players[x]}: {scores[x]}")
    
    if x != 0:
        if len(scores[x]) < shortest_list and len(scores[x]) > 0:
            shortest_list = len(scores[x])
        
            winner = players[x]
    
        elif len(scores[x]) == shortest_list:
            if players[x] != winner:
                winners = [winner]
        
                winners += [players[x]]

if winner != 0:
    if not winners and shortest_list > 0:
        print(f"The winner is {winner} in {shortest_list} rolls!")

    elif winners and shortest_list > 0:
        print(f"The winners are {winners} in {shortest_list} rolls!")

else:
    print("No winner this game.")
