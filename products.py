import re
import random

# ===== CATEGORY MAPPING =====
CATEGORY_MAP = {
    "Staples": "Food and Beverages",
    "Biscuits": "Food and Beverages",
    "Noodles": "Food and Beverages",
    "Dairy": "Food and Beverages",
    "Ready to cook": "Food and Beverages",
    "Spices": "Food and Beverages",
    "Chips": "Food and Beverages",
    "beverages": "Food and Beverages",

    "Oral Care": "Personal Care",
    "Personal Wash": "Personal Care",
    "Hair Care": "Personal Care",
    "Gel bars": "Personal Care",
    "Moisturizing Bars": "Personal Care",
    "Shower Gels": "Personal Care",
    "Handwash": "Personal Care",
    "Perfume Mist": "Personal Care",
    "Bath Accessories": "Personal Care",
    "Soap": "Personal Care",
    "Body Wash/Shower Product": "Personal Care",
    "Shampoos": "Personal Care",
    "Conditioners": "Personal Care",
    "Shampoo & Conditioner": "Personal Care",
    "Miracle range": "Personal Care",
    "Dishwashing Liquids": "Personal Care",
    "Dishwasher Tablets": "Personal Care",
    "Liquid Detergents": "Personal Care",
    "Razors & cartridges": "Personal Care",
    "Shaving Creams": "Personal Care",
    "Foams & Gels": "Personal Care",
    "Aftershaves & SKin care": "Personal Care",
    "Grooming Accessories": "Personal Care",
    "Moisturizing & Creams": "Personal Care",
    "Serums & treatments": "Personal Care",
    "Cleaners": "Personal Care",
    "Eye care": "Personal Care",
    "Spcialty & New launches": "Personal Care",
    "Hair removal Creams": "Personal Care",
    "Wax Strips": "Personal Care",
    "Men's Range": "Personal Care",



    "Antiseptics": "Health and Hygiene",
    "Disinfectants": "Health and Hygiene",
    "Soap" : "Health and Hygiene",
    "Hand wash": "Health and Hygiene",
    "Surface Disinfectant": "Health and Hygiene",
    "Wipes": "Health and Hygiene",
    "Clothes Disinfectant": "Health and Hygiene",
    "Mask": "Health and Hygiene",
    "Hand Hygiene": "Health and Hygiene",
    "Body Wash": "Health and Hygiene",
    "Home Disinfectant": "Health and Hygiene",
    "Laundry Hygiene": "Health and Hygiene",
    "Wipes & Sprays": "Health and Hygiene",

    "Pant Diapers": "Baby and Child Care",
    "Baby Wipes": "Baby and Child Care",
    "Taped diapers": "Baby and Child Care",


    "Detergent powder": "Household Cleaning",
    "Liquid Detergents": "Household Cleaning",
    "pods": "Household Cleaning",
    "Dishwashing Liquids": "Household Cleaning",
    "Dishwasher Tablets": "Household Cleaning",
    "Toilet Cleaners": "Household Cleaning",
    "Bathroom Cleaners": "Household Cleaning",
    "Incistern blocks": "Household Cleaning",
    "Powder strain removers": "Household Cleaning",
    "Liquid stain removers": "Household Cleaning",
    "Special Range": "Household Cleaning",

    "Chocolates": "Confectionery and Chocolate",
    "Candy": "Confectionery and Chocolate",

    "Skin Care": "Beauty and Cosmetics",
    "Cosmetics": "Beauty and Cosmetics",

    "Medicated Lozenges": "Pharmaceuticals",
    "Sugar- Free Lozenges": "Pharmaceuticals",
    "Special Variants": "Pharmaceuticals",
}

# ===== PACK SIZE RULES =====
PACK_SIZE_RULES = {
    "powder": ["100g", "500g", "1kg"],
    "liquid": ["100ml", "250ml", "500ml", "1L"],
    "snacks": ["30g", "60g", "120g"],
    "chocolate": ["20g", "40g", "80g"],
    "diapers": ["S", "M", "L", "XL"],
    "default": ["1 unit"]
}

def infer_pack_type(name):
    n = name.lower()
    if any(x in n for x in ["atta", "flour", "powder"]):
        return "powder"
    if any(x in n for x in ["oil", "wash", "liquid", "shampoo", "detergent"]):
        return "liquid"
    if any(x in n for x in ["biscuit", "chips", "namkeen"]):
        return "snacks"
    if any(x in n for x in ["chocolate", "candy"]):
        return "chocolate"
    if "pampers" in n:
        return "diapers"
    if "cigarette" in n:
        return "cigarettes"
    return "default"

def generate_mrp(pack, brand):
    base = {
        "ITC": 40,
        "P&G": 75,
        "Reckitt": 65
    }[brand]

    multiplier = 1
    if "kg" in pack:
        multiplier = 5
    elif "1L" in pack:
        multiplier = 4
    elif "500" in pack:
        multiplier = 3
    elif pack in ["XL", "XXL"]:
        multiplier = 6
    elif "20 sticks" in pack:
        multiplier = 5

    return round(base * multiplier + random.randint(5, 25), 2)

def parse_txt(path, brand):
    rows = []
    sub_brand = None
    sub_category = None

    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            if line.isupper():
                sub_category = line.title()
                continue

            if line.endswith(":"):
                sub_brand = line.replace(":", "")
                continue

            psku = re.sub(r"\(.*?\)", "", line).strip()
            packs = re.findall(r"\((.*?)\)", line)

            if packs:
                pack_sizes = [p.strip() for p in packs[0].split(",")]
            else:
                pack_type = infer_pack_type(psku)
                pack_sizes = PACK_SIZE_RULES[pack_type]

            for pack in pack_sizes:
                rows.append({
                    "brand": brand,
                    "sub_brand": sub_brand,
                    "category": CATEGORY_MAP.get(sub_category, "Others"),
                    "sub_category": sub_category,
                    "psku": psku,
                    "sku": f"{psku} {pack}",
                    "pack_size": pack,
                    "mrp": generate_mrp(pack, brand)
                })

    return rows

def generate_products():
    data = []
    data += parse_txt("ITC.txt", "ITC")
    data += parse_txt("PG.txt", "P&G")
    data += parse_txt("reckitt.txt", "Reckitt")
    return data
