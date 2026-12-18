from art import logo
print(f"{logo} \n")
print("Welcome to the secret auction program.")
should_continue = True
bids = {}
# TODO-3: Whether if new bids need to be added
while should_continue == True:
    # TODO-1: Ask the user for input
    name = input("What is your name? \n")
    bid = int(input("What is your bid?: $"))
    # TODO-2: Save data into dictionary {name: price}
    bids[name] = bid
    go_again = input("Are there any other bidders? Type 'yes' or 'no'.")
    if go_again == "no":
        should_continue = False
        # TODO-4: Compare bids in dictionary

        winner = max(bids, key=bids.get)
        biggest_value = max(bids.values())
        print(f"The winner is {winner} with ${biggest_value}")
    elif go_again == "yes":
        print("\n" * 100)



