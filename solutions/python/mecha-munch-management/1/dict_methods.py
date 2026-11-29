"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """

    for item in items_to_add:
        if item in current_cart:
            current_cart[item] += 1
        else:
            current_cart[item] = 1

    return current_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """

    result = {}
    for note in notes:
        if note in result:
            result[note] += 1
        else:
            result[note] = 1

    return result


def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """

    recipes = ideas
    for recipe_name, new_recipe in recipe_updates:
        recipes[recipe_name] = new_recipe

    return recipes



def sort_entries(cart):
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """

    return dict(sorted(cart.items()))

        


def send_to_store(cart, aisle_mapping):
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """

    result = {}
    for name, qty in dict(sorted(cart.items(), reverse=True)).items():
        aisle_info = aisle_mapping[name]
        new_list = [qty] + aisle_info
        result[name] = new_list

    return result

print(send_to_store({"Banana": 3, "Apple": 2, "Orange": 1, "Milk": 2},
        {
            "Banana": ["Aisle 5", False],
            "Apple": ["Aisle 4", False],
            "Orange": ["Aisle 4", False],
            "Milk": ["Aisle 2", True],
        }))
    


def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """

    for key, value in fulfillment_cart.items():
        item = store_inventory[key]
        item[0] -= value[0]
        if item[0] <= 0:
            item[0] = 'Out of Stock'
    return store_inventory
