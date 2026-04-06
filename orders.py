import random
from datetime import date, timedelta

# ------------------------------------------------
# Date range
# ------------------------------------------------
START_DATE = date(2023, 6, 1)
END_DATE = date(2025, 12, 31)

# ------------------------------------------------
# Store behavior mapping
# ------------------------------------------------
STORE_ORDER_RULES = {
    "Hypermarket": (6, 12, 1200, 3500),
    "Supermarket": (4, 8, 700, 1800),
    "Large": (3, 6, 600, 1500),
    "Medium": (2, 4, 300, 900),
    "Small": (1, 3, 100, 400)
}


def generate_date_range(start, end):
    days = (end - start).days
    return [start + timedelta(days=i) for i in range(days + 1)]


def day_multiplier(current_date):
    multiplier = 1.0

    # Salary / billing cycle spikes
    if current_date.day == 1:
        multiplier *= 1.8
    elif current_date.day == 10:
        multiplier *= 1.5

    # Weekend spike
    if current_date.weekday() >= 5:
        multiplier *= 1.2

    # Year growth
    if current_date.year == 2023:
        multiplier *= 0.7
    elif current_date.year == 2025:
        multiplier *= 1.3

    return multiplier


# ------------------------------------------------
# MAIN GENERATOR
# ------------------------------------------------
def generate_orders(stores, target_orders=800_000):

    orders = []
    dates = generate_date_range(START_DATE, END_DATE)

    base_daily_orders = target_orders // len(dates)

    for current_date in dates:

        multiplier = day_multiplier(current_date)
        orders_today = int(base_daily_orders * multiplier)

        for _ in range(orders_today):
            store = random.choice(stores)
            rules = STORE_ORDER_RULES[store["store"]]

            total_items = random.randint(rules[0], rules[1])
            total_value = round(random.uniform(rules[2], rules[3]), 2)

            orders.append({
                "order_date": current_date,
                "store_id": store["store_id"],
                "total_items": total_items,
                "total_order_value": total_value
            })

    return orders
