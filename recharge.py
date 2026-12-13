def recharge_battery(battery_level, amount):
    """
    Recharge the battery by a specified amount.

    Parameters:
    battery_level (int): The current battery level (0-100).
    amount (int): The amount to recharge the battery.

    Returns:
    int: The new battery level after recharging.
    """
    if battery_level < 0 or battery_level > 100:
        raise ValueError("Battery level must be between 0 and 100.")
    
    if amount < 0:
        raise ValueError("Recharge amount must be non-negative.")

    new_battery_level = battery_level + amount
    if new_battery_level > 100:
        new_battery_level = 100

    return new_battery_level
