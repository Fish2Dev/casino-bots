import random as r
gambit_money = None
gambit_m_base = None
gambit_losses = 0
import sys

rounds = 1
player_payout_ratio = 1
gambit_payout_ratio = 1
# Lists of numbers needed for bets
red_nums = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
street_start_nums = [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34]
double_street_start_nums = [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31]
odd_nums = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35]
high_nums = [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
dozen_1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
dozen_2 = [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
dozen_3 = [25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
column_1 = [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34]
column_2 = [2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35]
column_3 = [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36]
horizontal_splits = [
    [1, 2], [2, 3],
    [4, 5], [5, 6],
    [7, 8], [8, 9],
    [10, 11], [11, 12],
    [13, 14], [14, 15],
    [16, 17], [17, 18],
    [19, 20], [20, 21],
    [22, 23], [23, 24],
    [25, 26], [26, 27],
    [28, 29], [29, 30],
    [31, 32], [32, 33],
    [34, 35], [35, 36],
]
vertical_splits = [
    [1, 4], [2, 5], [3, 6],
    [4, 7], [5, 8], [6, 9],
    [7, 10], [8, 11], [9, 12],
    [10, 13], [11, 14], [12, 15],
    [13, 16], [14, 17], [15, 18],
    [16, 19], [17, 20], [18, 21],
    [19, 22], [20, 23], [21, 24],
    [22, 25], [23, 26], [24, 27],
    [25, 28], [26, 29], [27, 30],
    [28, 31], [29, 32], [30, 33],
    [31, 34], [32, 35], [33, 36],
]
all_splits = horizontal_splits + vertical_splits
squares = [
    [1, 2, 4, 5], [2, 3, 5, 6],
    [4, 5, 7, 8], [5, 6, 8, 9],
    [7, 8, 10, 11], [8, 9, 11, 12],
    [10, 11, 13, 14], [11, 12, 14, 15],
    [13, 14, 16, 17], [14, 15, 17, 18],
    [16, 17, 19, 20], [17, 18, 20, 21],
    [19, 20, 22, 23], [20, 21, 23, 24],
    [22, 23, 25, 26], [23, 24, 26, 27],
    [25, 26, 28, 29], [26, 27, 29, 30],
    [28, 29, 31, 32], [29, 30, 32, 33],
    [31, 32, 34, 35], [32, 33, 35, 36],
]



bet_ids = {
    1: "Red or Black",
    2: "Odd or Even",
    3: "High or Low",
    4: "Dozens",
    5: "Columns",
    6: "Straight Up",
    7: "Split",
    8: "Street",
    9: "Square",
    10: "Double Street",
    11: "Basket",
}

def roulette_main(p_money):
    global rounds
    global gambit_money
    global gambit_m_base
    print("Dealer: Welcome to Roulette! Unlike the classic, this is competitive roulette!")
    print("Dealer: You'll be going up against Gambit, a master bot at this game!")
    print("Dealer: Here's how it works...You and Gambit each get 25 spins! Whoever makes the most money after 25 spins wins a jackpot!")
    print("Dealer: I'd reccomend pulling up a betting grid online to reference when making bets!")
    input("Dealer: Are you guys ready to roulette?! (enter to continue) ")
    gambit_money = p_money
    gambit_m_base = int(gambit_money * 0.05)
    for _ in range (1, 26):
        p_money = roulette_round(p_money)
        rounds += 1
        if p_money <= 0:
            print("Dealer: Sorry amigo, you got no money left to spare! Maybe you might have better luck next time!")
            print("The guards grab you by the shoulders and throw you out.")
            input("Maybe you will have better luck next time... (enter to continue)")
            sys.exit()
        elif gambit_money <= 0:
            pass

def gambit_calc_bet(rounds, player_money):
    global gambit_losses
    global gambit_m_base
    global gambit_money
    bet_type = ""
    bet_val = ""
    if rounds <= 10:
        random_bet = r.randint(1, 3)
        if random_bet == 1:
            bet_type = "Red or Black"
        elif random_bet == 2:
            bet_type = "Odd or Even"
        else:
            bet_type = "High or Low"
        if bet_type == "Red or Black":
            if r.randint(1, 2) == 1:
                bet_val = "r"
            else:
                bet_val = "b"
        elif bet_type == "Odd or Even":
            if r.randint(1, 2) == 1:
                bet_val = "o"
            else:
                bet_val = "e"
        elif bet_type == "High or Low":
            if r.randint(1, 2) == 1:
                bet_val = "h"
            else:
                bet_val = "l"
    else:
        if player_money > gambit_money:
            # gambit is ahead
            pass
        elif player_money == gambit_money:
            # gambit is equal
            pass
        else:
            # gambit is behind
            pass
    return gambit_m_base, bet_type, bet_val
        





def roulette_round(p_money):
    global gambit_losses
    global gambit_m_base
    global gambit_money
    global rounds
    global player_payout_ratio
    input("Dealer: Let's get to betting!!! (enter to continue) ")
    print()
    print(f"Spin {rounds}")
    print()
    print("Pick your bet:")
    print()
    print("Options:")
    print()
    print("Outside Bets:")
    print("1 - Red or Black")
    print("2 - Odd or Even")
    print("3 - High or Low")
    print("4 - Dozens")
    print("5 - Columns")
    print("Inside Bets:")
    print("6 - Straight Up")
    print("7 - Split")
    print("8 - Street")
    print("9 - Square")
    print("10 - Double Street")
    print()
    player_chosen_bet = 11
    player_bet_val = []
    while player_chosen_bet >= 11:
        try:
            player_chosen_bet = int(input("Pick the number corresponding to the bet you wanna pick! "))
        except (ValueError, TypeError):
            continue
    if player_chosen_bet == 1:
        bet_choice = ""
        while bet_choice not in ("r", "b"):
            bet_choice = input("Red or Black? R for red and B for black! ").lower()
        player_bet_val.append(bet_choice)
    elif player_chosen_bet == 2:
        bet_choice = ""
        while bet_choice not in ("o", "e"):
            bet_choice = input("Odd or Even? O for odd and E for even! ").lower()
        player_bet_val.append(bet_choice)
    elif player_chosen_bet == 3:
        bet_choice = ""
        while bet_choice not in ("h", "l"):
            bet_choice = input("High or Low? H for high and L for low! ").lower()
        player_bet_val.append(bet_choice)
    elif player_chosen_bet == 4:
        bet_choice = ""
        while bet_choice not in ("1", "2", "3"):
            bet_choice = input("Pick a Dozen! Dozen 1 (1-12), Dozen 2 (13-24), or Dozen 3 (25-36). Type the corresponsing dozen number! ")
        player_bet_val.append("d" + bet_choice)
    elif player_chosen_bet == 5:
        bet_choice = ""
        while bet_choice not in ("1", "2", "3"):
            bet_choice = input("Pick a Column! Column 1, Column 2, or Column 3. Type the corresponsing column number! ")
        player_bet_val.append("c" + bet_choice)
    elif player_chosen_bet == 6:
        bet_choice = ""
        while bet_choice not in ({str(i) for i in range(37)}):
            bet_choice = input("Daring Bet! Go ahead, pick a number (0-36), any number! ")
        player_bet_val.append(int(bet_choice))
    elif player_chosen_bet == 7:
        while True:
            bet_choice = ""
            while bet_choice not in ({str(i) for i in range(1, 36)}):
                bet_choice = input("Choose A Split! Type the first/lower number of the split you want! ")
            player_bet_val.append(int(bet_choice))
            bet_choice = ""
            while bet_choice not in ({str(i) for i in range(2, 37)}):
                bet_choice = input("Choose A Split! Type the second/higher number of the split you want! ")
            player_bet_val.append(int(bet_choice))
            if player_bet_val not in all_splits:
                player_bet_val.clear()
                print("That ain't a split amigo!")
            else:
                break
    elif player_chosen_bet == 8:
        bet_choice = ""
        while bet_choice not in ({str(i) for i in range(1, 37, 3)}):
            bet_choice = input("Choose A Street! Type the first number of the street you want! ")
        player_bet_val.append(int(bet_choice))
        player_bet_val.append(int(bet_choice) + 1)
        player_bet_val.append(int(bet_choice) + 2)
    elif player_chosen_bet == 9:
        bet_choice = ""
        while bet_choice not in ({str(i) for i in range(1, 33) if i % 3 != 0}):
            bet_choice = input("Choose A Square! Type the first number/top left corner of the square you want! ")
        player_bet_val.append(int(bet_choice))
        player_bet_val.append(int(bet_choice) + 1)
        player_bet_val.append(int(bet_choice) + 3)
        player_bet_val.append(int(bet_choice) + 4)
    elif player_chosen_bet == 10:
        bet_choice = ""
        while bet_choice not in ({str(i) for i in range(1, 32, 3)}):
            bet_choice = input("Choose A Double Street! Type the first number of the double street you want! ")
        player_bet_val.append(int(bet_choice))
        player_bet_val.append(int(bet_choice) + 1)
        player_bet_val.append(int(bet_choice) + 2)
        player_bet_val.append(int(bet_choice) + 3)
        player_bet_val.append(int(bet_choice) + 4)
        player_bet_val.append(int(bet_choice) + 5)

    chosen_bet_val = 0
    while True:
        try:
            chosen_bet_val = int(input("How much you wanna bet? "))
        except (ValueError, TypeError):
            print("That ain't a number! Please type a valid number for your bet!")
            continue
        if chosen_bet_val <= 0:
            print("You have to bet at least a dollar!")
        elif chosen_bet_val > p_money:
            print("You don't got that much money amigo!")
        else:
            break

    if r.randint(1,2) == 1:
        print(f"Gambit: {bet_ids[player_chosen_bet]}...You sure about that pal?")
    elif r.randint(1,3) == 1:
        print(f"Gambit: Well you're something new...Never seen a {bet_ids[player_chosen_bet]} guy dare to challenge me...This'll be fun :)")
    elif r.randint(1,4) == 1:
        print(f"Gambit: Wow...Just wait until Apex & House see this...{bet_ids[player_chosen_bet]} huh?")
    elif r.randint(1,5) == 1:
        print(f"Gambit: In my 20 months of training...I have never seen a bet like this...You'll be fun Mr. {bet_ids[player_chosen_bet]} :)")
    elif r.randint(1,10) == 1:
        print(f"Gambit: Hey! Get me a drink, the cold one yes...I have a feeling this match will be unforgettable...Let's see what you can do Mr. {bet_ids[player_chosen_bet]}.")
    elif r.randint(1,20) == 1:
        print(f"Gambit: Charming aren't you Mr. {bet_ids[player_chosen_bet]}?")
    elif r.randint(1,100) == 1:
        print(f"Gambit: Hundreds have lost fortunes playing me, what makes you think you're different Mr. {bet_ids[player_chosen_bet]}?")
    else:
        print(f"Gambit: {bet_ids[player_chosen_bet]}...Interesting choice, though no match for me.")
        player_track_money = p_money
    gambit_bet_amt, gambit_bet_type, gambit_bet_val = gambit_calc_bet(rounds, player_track_money)
    input("Dealer: Alright Gambit, got a bet in mind? (enter to continue)")
    if gambit_bet_val in ("r","b"):
        print("Gambit: Let's go for Red or Black.")
        if gambit_bet_val == "r":
            print("Dealer: Red or Black, Gambit?")
            print("Gambit: Let's go for Red, why not?")
        else:
            print("Dealer: Red or Black, Gambit?")
            print("Gambit: Let's take the theme of Noir, Put me down for Black.")
    elif gambit_bet_val in ("o", "e"):
        print("Gambit: Let's go for Odd or Even.")
        if gambit_bet_val == "o":
            print("Dealer: Odd or Even, Gambit?")
            print("Gambit: Go with the odds my friend. I'll take Odd.")
        else:
            print("Dealer: Odd or Even, Gambit?")
            print("Gambit: Go against the odds my friend. I'll take Even.")
    elif gambit_bet_val in ("h", "l"):
        print("Gambit: Let's go for High or Low.")
        if gambit_bet_val == "h":
            print("Dealer: High or Low, Gambit?")
            print("Gambit: You already know, High all the way.")
        else:
            print("Dealer: High or Low, Gambit?")
            print("Gambit: Why not we switch it up this time...Let's go for Low.")
    input("Dealer: Time to roulette! Let's spin!!! (enter to continue)")
    ball_number = r.randint(0, 36)
    input("The ball spins round and round...round and round... (enter to continue) ")
    input("The ball slowly comes to a stop...and lands in a pocket. (enter to continue) ")
    input(f"Dealer: Looks like the lucky number is {ball_number}! (enter to continue) ")
    player_won = None
    gambit_won = None
    if player_chosen_bet == 1:
        player_payout_ratio = 1
        if player_bet_val[0] == "r":
            if ball_number in red_nums:
                player_won = True
            else:
                player_won = False
        else:
            if (ball_number not in red_nums) and ball_number != 0:
                player_won = True
            else:
                player_won = False
    elif player_chosen_bet == 2:
        player_payout_ratio = 1
        if player_bet_val[0] == "o":
            if ball_number in odd_nums:
                player_won = True
            else:
                player_won = False
        else:
            if ball_number not in odd_nums:
                player_won = True
            else:
                player_won = False
    elif player_chosen_bet == 3:
        player_payout_ratio = 1
        if player_bet_val[0] == "h":
            if ball_number in high_nums:
                player_won = True
            else:
                player_won = False
        else:
            if ball_number not in high_nums:
                player_won = True
            else:
                player_won = False
    elif player_chosen_bet == 4:
        player_payout_ratio = 2
        if player_bet_val[0] == "d1":
            if ball_number in dozen_1:
                player_won = True
            else:
                player_won = False
        elif player_bet_val[0] == "d2":
            if ball_number in dozen_2:
                player_won = True
            else:
                player_won = False
        else:
            if ball_number in dozen_3:
                player_won = True
            else:
                player_won = False
    elif player_chosen_bet == 5:
        player_payout_ratio = 2
        if player_bet_val[0] == "c1":
            if ball_number in column_1:
                player_won = True
            else:
                player_won = False
        elif player_bet_val[0] == "c2":
            if ball_number in column_2:
                player_won = True
            else:
                player_won = False
        else:
            if ball_number in column_3:
                player_won = True
            else:
                player_won = False
    elif player_chosen_bet == 6:
        player_payout_ratio = 35
        if player_bet_val[0] == ball_number:
            player_won = True
        else:
            player_won = False
    elif player_chosen_bet == 7:
        player_payout_ratio = 17
        if ball_number in player_bet_val:
            player_won = True
        else:
            player_won = False
    elif player_chosen_bet == 8:
        player_payout_ratio = 11
        if ball_number in player_bet_val:
            player_won = True
        else:
            player_won = False
    elif player_chosen_bet == 9:
        player_payout_ratio = 8
        if ball_number in player_bet_val:
            player_won = True
        else:
            player_won = False
    elif player_chosen_bet == 10:
        player_payout_ratio = 5
        if ball_number in player_bet_val:
            player_won = True
        else:
            player_won = False
    if gambit_bet_type == "Red or Black":
        gambit_payout_ratio = 1
        if gambit_bet_val == "r":
            if ball_number in red_nums:
                gambit_won = True
            else:
                gambit_won = False
        else:
            if ball_number not in red_nums:
                gambit_won = True
            else:
                gambit_won = False
    elif gambit_bet_type == "Odd or Even":
        gambit_payout_ratio = 1
        if gambit_bet_val == "o":
            if ball_number in odd_nums:
                gambit_won = True
            else:
                gambit_won = False
        else:
            if ball_number not in odd_nums:
                gambit_won = True
            else:
                gambit_won = False
    elif gambit_bet_type == "High or Low":
        gambit_payout_ratio = 1
        if gambit_bet_val == "h":
            if ball_number in high_nums:
                gambit_won = True
            else:
                gambit_won = False
        else:
            if ball_number not in high_nums:
                gambit_won = True
            else:
                gambit_won = False

    if player_won == True:
        print("Dealer: Well, looks like you won good amigo!")
        print("Gambit: Lucky aren't ya?")
    elif player_won == False:
        print("Dealer: Well, better luck next time amigo!")
        print("Gambit: Welp, You'll get used to it.")

    if gambit_won == True:
        print("Dealer: Well Gambit, won as always?")
        print("Gambit: Ah yes, as always.")
    elif gambit_won == False:
        print("Dealer: Well Gambit, this is surprising.")
        print("Gambit: Don't worry, it always happens once in a while.")

    input("Dealer: Alright, time to payout! (enter to continue)")

    if player_won == True:
        p_money += (chosen_bet_val * player_payout_ratio)
    else:
        p_money += (chosen_bet_val * -1)

    if gambit_won == True:
        gambit_money += (gambit_bet_amt * gambit_payout_ratio)
    else:
        gambit_money += (gambit_bet_amt * -1)

    if player_won == True:
        print(f"Dealer: Alright! You ended up winning about ${chosen_bet_val * player_payout_ratio}. That's a good payout!")
    else:
        print(f"Dealer: Alright! You ended up losing about ${(chosen_bet_val * player_payout_ratio) * -1}. Better luck next time!")

    if gambit_won == True:
        print(f"Dealer: Gambit, you won about ${gambit_bet_amt * gambit_payout_ratio}.")
        print("Gambit: Pretty standard I'd say.")
    else:
        print(f"Dealer: Gambit, you loss about ${gambit_bet_amt}.")
        print("Gambit: Not too bad, I can recover.")

    print(f"Dealer: Alright you have about ${p_money} left in your bankroll.")
    print(f"Dealer: Gambit you have about ${gambit_money} left for today's session.")
    input("Dealer: Alright everybody happy? Let's move onto the next round! (enter to continue)")

    if gambit_won == True:
        gambit_m_base = int(gambit_money * 0.05)
        gambit_losses = 0
    else:
        gambit_losses += 1
        if gambit_losses >= 4:
            gambit_m_base = int(gambit_money * 0.05)
            gambit_losses = 0
        else:
            gambit_m_base *= 2



    return p_money
    

    









