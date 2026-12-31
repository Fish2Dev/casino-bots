import roulette as roul

player_money = 1000
valid_games = ["roulette", "blackjack", "poker"]
print("Welcome To The Royal Flush Casino!")
print("As a bonus for this being your first time, here's a $1000 voucher you can use to gamble on our wild games!")
print("But remember! Your bankroll is shared across all our games!")
print("Just a note, our casino isn't exactly the usual casino. Instead of going up against some measly humans, you will go up against our finest casino bots!")
print("Pick a game, win against the bot and you win a jackpot! But, it isn't that easy. It takes some good luck and skill to beat these bots.")
print("But remember to not go bankrupt in a single game. The minimum buy in for all our games is 100 bucks.")
print("And don't worry, whatever you buy in for, the bots will also buy in for to make things fair!")
print("So, go right ahead! Pick a game and go earn some money!!!")
print()

print("Roulette - Go against Gambit and win the table!")
print("Blackjack - Take on House and see if the \"house\" really always wins.")
print("Crash - Go beat Apex in a ride the market game!")

print()
chosen_game = ""
while True:
    chosen_game = input("Type the name of the game you want to play! ").lower()

    if chosen_game in valid_games:
        break

    print("\nThat ain't a game we got amigo!\n")
if chosen_game == "roulette":
    while True:
        try:
            player_game_bet_amt = int(input("How much are you buying in for? "))
        except (ValueError, TypeError):
            print("Please type a valid number!")
            continue
        if player_game_bet_amt < 100:
            print("You have to buy in for atleast 100 dollars!")
        elif player_game_bet_amt > player_money:
            print("You're not that rich! Pick an amount within your budget.")
        else:
            break
    player_money -= player_game_bet_amt
    roul.roulette_main(int(player_game_bet_amt))
    player_money += player_game_bet_amt
