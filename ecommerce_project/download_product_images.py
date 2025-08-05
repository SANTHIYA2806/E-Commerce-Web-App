from duckduckgo_search import DDGS
import requests
import os
from PIL import Image
from io import BytesIO

# ✅ List of all product names
product_names = [
    "Rice", "Wheat flour", "Pulses", "Cooking oil", "Sugar", "Salt", "Tea powder", "Coffee powder",
    "Spices", "Instant noodles", "Breakfast cereals", "Biscuits", "Snacks", "Pickles", "Jams",
    "Refrigerator", "Washing machine", "Microwave oven", "Air conditioner", "Ceiling fan", "Water purifier",
    "Mixer grinder", "Electric kettle", "Induction cooktop", "Iron box", "Vacuum cleaner", "Room heater",
    "Air cooler", "Toaster", "Dishwasher",
    "T-shirts", "Shirts", "Jeans", "Trousers", "Kurtis", "Sarees", "Dresses", "Skirts", "Shorts", "Leggings",
    "Jackets", "Sweaters", "Innerwear", "Nightwear", "Ethnic wear sets",
    "Building blocks", "Remote control cars", "Dolls", "Puzzle games", "Board games", "Soft toys",
    "Toy kitchen sets", "Educational toys", "Musical toys", "Toy trains", "Art kits", "Play tents",
    "Water toys", "Toy guns", "Ride-on toys",
    "Lipstick", "Foundation", "Compact powder", "Eyeliner", "Mascara", "Blush", "Eyeshadow",
    "Makeup remover", "Primer", "BB cream", "Nail polish", "Lip balm", "Setting spray", "Concealer",
    "Highlighter",
    "Pressure cooker", "Non-stick pan", "Frying pan", "Saucepan", "Mixing bowls", "Chopping board",
    "Knife set", "Measuring cups", "Storage containers", "Spice rack", "Tongs", "Whisk", "Grater",
    "Peeler", "Kitchen towels",
    "Casual shoes", "Formal shoes", "Sports shoes", "Sandals", "Slippers", "Flip-flops", "Loafers",
    "Heels", "Boots", "Sneakers", "Crocs", "Ballerinas", "Mojaris", "Kolhapuris", "Ankle boots",
    "Pens", "Pencils", "Erasers", "Sharpeners", "Notebooks", "Diaries", "Sticky notes", "Highlighters",
    "Markers", "Rulers", "Geometry box", "Stapler", "Paper clips", "Files", "Glue sticks",
    "Face wash", "Moisturizer", "Sunscreen", "Toner", "Serum", "Face scrub", "Face mask",
    "Body lotion", "Hand cream", "Lip scrub", "Night cream", "Under-eye cream", "Cleansing oil",
    "Aloe vera gel", "Body butter",
    "Necklaces", "Earrings", "Bangles", "Bracelets", "Rings", "Anklets", "Nose pins", "Maang tikka",
    "Waist chains", "Toe rings", "Pendant sets", "Chokers", "Hair accessories", "Brooches", "Armlets"
]

# ✅ Folder to save images
save_dir = "media/product_images"
os.makedirs(save_dir, exist_ok=True)

# ✅ Start downloading
with DDGS() as ddgs:
    for name in product_names:
        query = name + " product"
        filename = name.lower().replace("(", "").replace(")", "").replace(",", "").replace(" ", "_") + ".jpeg"
        filepath = os.path.join(save_dir, filename)

        if os.path.exists(filepath):
            print(f"✔️  Already exists: {filename}")
            continue

        print(f"🔍 Searching: {query}")
        results = list(ddgs.images(query, max_results=1))
        if not results:
            print(f"❌ No image found for: {name}")
            continue

        image_url = results[0]["image"]
        try:
            response = requests.get(image_url, timeout=10)
            image = Image.open(BytesIO(response.content)).convert("RGB")
            image.save(filepath, "JPEG")
            print(f"✅ Saved: {filename}")
        except Exception as e:
            print(f"⚠️  Error saving {name}: {e}")
