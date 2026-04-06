import random
from datetime import date, timedelta


def generate_transactions_for_store(
    store_id,
    orders,
    products,
    start_date,
    end_date
):
    """
    Generates transaction rows for ONE store
    Inspired by your classroom-style function
    """

    transactions = []
    delta = timedelta(days=1)

    current_date = start_date

    product_price_map = {
        p["product_id"]: p["selling_price"]
        for p in products
    }

    product_ids = list(product_price_map.keys())

    order_index = 0

    while current_date <= end_date and order_index < len(orders):

        # 🔥 Sales spike on 1st & 10th
        if current_date.day in (1, 10):
            daily_orders = random.randint(120, 180)
        else:
            daily_orders = random.randint(40, 80)

        for _ in range(daily_orders):
            if order_index >= len(orders):
                break

            order = orders[order_index]
            order_index += 1

            items = order["total_items"]

            chosen_products = random.sample(
                product_ids,
                min(items, len(product_ids))
            )

            for product_id in chosen_products:
                quantity = random.choices(
                    [1, 2, 3, 4, 5],
                    weights=[50, 30, 10, 7, 3]
                )[0]

                unit_price = product_price_map[product_id]
                line_total = round(unit_price * quantity, 2)

                transactions.append({
                    "order_id": order["order_id"],
                    "store_id": store_id,
                    "product_id": product_id,
                    "transaction_date": current_date,
                    "quantity": quantity,
                    "unit_price": unit_price,
                    "line_total": line_total
                })

        current_date += delta

    return transactions
