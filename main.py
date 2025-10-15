bid_entered = {}

enter_a_bid = True

while enter_a_bid:
    name = input("What is your name? \n")
    bid_amount = float(input("How much do you want to bid? \n£"))

    bid_entered[name] = bid_amount

    another_bid = input("Does anyone else wish to bid for the item? Type 'Y' or 'N'").lower()

    if another_bid == 'y':
        enter_a_bid = True
    else:
        enter_a_bid = False

highest_bid_key = max(bid_entered, key=bid_entered.get)

print(f"Congratulation {highest_bid_key} you won the action with a bid of £{bid_entered[highest_bid_key]} ")
