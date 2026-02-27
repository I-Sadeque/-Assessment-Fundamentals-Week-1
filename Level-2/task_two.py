"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []


def add_to_basket(item: dict) -> list:
    """Adds the items to the basket 1 by 1"""

    basket.append(item)
    return basket


def generate_receipt(basket: list) -> str:
    """checks each item that is in the basket and will make the 
    required string output for the receipt"""

    receipt = ""
    total = 0
    number_of_dups = 1

    # making sure that if the basket is empty to return before the loop
    if basket == []:
        return "Basket is empty"

    for items in basket:

        if (f"{items['name']} x {number_of_dups} - £{(items['price']*number_of_dups):.2f}\n") in receipt:
            number_of_dups += 1
            receipt = receipt.replace(
                (f"{items['name']} x {(number_of_dups - 1)} - £{(items['price']*(number_of_dups - 1)):.2f}\n"),
                (f"{items['name']} x {number_of_dups} - £{(items['price']*number_of_dups):.2f}\n")
            )
        else:
            number_of_dups = 1
            if items['price'] > 0:
                receipt += (f"{items['name']} x {number_of_dups} - £{items['price']:.2f}\n")
            else:
                receipt += (f"{items['name']} x {number_of_dups} - Free\n")

        total += items['price']

    receipt += (f"Total: £{total:.2f}")

    return receipt


if __name__ == "__main__":
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Milk",
        "price": 0.80
    })
    add_to_basket({
        "name": "Butter",
        "price": 1.20
    })
    print(generate_receipt(basket))
