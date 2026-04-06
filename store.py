def generate_store():
    """
    Generates store master data
    """
    stores = [
        "Hypermarket",
        "Supermarket",
        "Large",
        "Medium",
        "Small"
    ]

    return [{"store": s} for s in stores]
