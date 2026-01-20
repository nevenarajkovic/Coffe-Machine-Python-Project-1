
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffe": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "coffe": 24,
            "milk": 150,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "coffe": 24,
            "milk": 100,
        },
        "cost": 3,
    }
}

profit = 0
resource = {
    "water": 300,
    "coffe": 100,
    "milk": 200,
}


def is_resource_sufficient(order_ingredients):
    # Returns True when order can be made, False if "ingredients" are insuffucient
    for item in order_ingredients:
        if order_ingredients[item] >= resource[item]:
            print(f"Sorry, there is not enough {item}.")
            return False
    return True


def process_coins():
    # Returns the total calculated from coins inserted.
    print("Please insert coins.")
    total = int(input("How many 2€ coins? : ")) * 2.00
    total += int(input("How many 1€ coins? : ")) * 1.00
    total += int(input("How many 50 cent coins? : ")) * 0.50
    total += int(input("How many 20 cent coins? : ")) * 0.20
    total += int(input("How many 10 cent coins? : ")) * 0.10
    return total


def is_trasaction_successful(money_received, drink_cost):
    # Return True when the payment is accepted, or False if money is insufficient.
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        print(f"Here is {change}€ in change.")
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry, that is not enough money. Money refunded.")
        return False


def make_coffe(drink_name, order_ingredients):
    # Deduct the required ingredients from the resource
    for item in order_ingredients:
        resource[item] -= order_ingredients[item]
    print(f"Here is your {drink_name} ☕")


is_on = True

# Every time the drink is prepared, the initial question should be prompted again to serve the next customer.
while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino): ")

    # Turn off the Coffee Machine by entering “off” to the prompt.
    if choice == "off":
        is_on = False
    # When the user enters “report” to the prompt, a report should be generated that shows
    # the current resource values.
    elif choice == "report":
        print(f"Water: {resource["water"]}ml")
        print(f"Coffe: {resource["coffe"]}g")
        print(f"Milk: {resource["milk"]}ml")
        print(f"Money: {profit}€")
    # When the user chooses a drink, the program should check if there are enough
    # resources to make that drink.
    else:
        drink = MENU[choice]
        if is_resource_sufficient(drink["ingredients"]):
            payment = process_coins()
            if is_trasaction_successful(payment, drink["cost"]):
                make_coffe(choice, drink["ingredients"])
