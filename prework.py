
# This python code calculate NC Zoo ticket cost
zoo_name = "NC Zoo"
ticket_price_adult = 15
ticket_price_under_3 = 0

print(
    "Welcome to", zoo_name + ".",
    "Ticket price for adult: $", ticket_price_adult,
    "Children under 3 - Free."
)

has_ticket = input("Do you have a ticket? Enter 1 for yes or 0 for no: ")

if has_ticket == "1":
    print("You may enter the zoo. Enjoy your visit!")

else:
    adult_ticket_total = int(
        input("Please enter how many adult tickets you would like to buy: ")
    )
    under_3_ticket_total = int(
        input("Please enter how many children under 3 you have: ")
    )

    total_price = (
        adult_ticket_total * ticket_price_adult
        + under_3_ticket_total * ticket_price_under_3
    )

    print("Your total is $", total_price)
