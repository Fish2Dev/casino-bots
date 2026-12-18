import random as r
g_money = 1000
m_base = 20
m_loss = 0
inital_rounds = 10

rounds = 0
# Lists of numbers needed for bets
red_nums = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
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
    print("Dealer: Welcome to Roulette! Unlike the classic, this is competitive roulette!")
    print("Dealer: You'll be going up against Gambit, a master bot at this game!")
    print("Dealer: Here's how it works...You and Gambit each get 25 spins! Whoever makes the most money after 25 spins wins a jackpot!")
    print("Dealer: I'd reccomend pulling up a betting grid online to reference when making bets!")
    input("Dealer: Are you guys ready to roulette?! (enter to continue)")
    rounds += 1
    while rounds <= 25:
        roulette_round(p_money)

def roulette_round(p_money):
    global rounds
    input("Dealer: Let's get to betting!!! (enter to continue)")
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
    print("11 - Basket")
    print()
    player_chosen_bet = 12
    player_bet_val = []
    while player_chosen_bet >= 12:
        player_chosen_bet = int(input("Pick the number corresponding to the bet you wanna pick! "))
    if player_chosen_bet == 1:
        rb_bet = ""
        while rb_bet not in ("r", "b"):
            rb_bet = input("Red or Black? R for red and B for black! ").lower()
        player_bet_val.append(rb_bet)
    elif player_chosen_bet == 2:
        oe_bet = ""
        while oe_bet not in ("o", "e"):
            oe_bet = input("Odd or Even? O for odd and E for even! ").lower()
        player_bet_val.append(oe_bet)
    elif player_chosen_bet == 3:
        hl_bet = ""
        while hl_bet not in ("h", "l"):
            hl_bet = input("High or Low? H for high and L for low! ").lower()
        player_bet_val.append(hl_bet)
    elif player_chosen_bet == 4:
        dozens_bet = ""
        while dozens_bet not in ("1", "2", "3"):
            dozens_bet = input("Pick a Dozen! Dozen 1 (1-12), Dozen 2 (13-24), or Dozen 3 (25-36). Type the corresponsing dozen number! ")
        player_bet_val.append("d" + dozens_bet)
    elif player_chosen_bet == 5:
        columns_bet = ""
        while columns_bet not in ("1", "2", "3"):
            columns_bet = input("Pick a Column! Column 1, Column 2, or Column 3. Type the corresponsing column number! ")
        player_bet_val.append("c" + columns_bet)

    if r.randint(1,2) == 1:
        print(f"Gambit: {bet_ids[player_chosen_bet]}...You sure about that pal?")
    else:
        print(f"Gambit: {bet_ids[player_chosen_bet]}...Interesting choice, though no match for me.")

    chosen_bet_val = 0
    while True:
        chosen_bet_val = int(input("How much you wanna bet? "))

        if chosen_bet_val <= p_money:
            break
        print("You don't got that much money amigo!")
    
    
    

    
