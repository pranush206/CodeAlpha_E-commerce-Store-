import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Product

products_data = [
    {
        "name": "Wireless Noise-Canceling Headphones",
        "description": "Immerse yourself in pure studio-grade audio with active noise cancellation, 40-hour long battery life, ultra-soft memory foam ear cushions, and seamless Bluetooth 5.3 connectivity.",
        "price": 199.99,
        "old_price": 249.99,
        "image": "/static/images/products/headphones.svg",
        "category": "Audio",
        "stock": 25,
        "rating": 4.8,
        "reviews_count": 142,
        "is_featured": True
    },
    {
        "name": "Ultra Smart Watch Pro",
        "description": "Stay ahead of your fitness and daily schedule. Features a vibrant AMOLED display, continuous SpO2 & heart-rate monitoring, built-in GPS, and 5 ATM water resistance.",
        "price": 149.99,
        "old_price": 189.99,
        "image": "/static/images/products/smartwatch.svg",
        "category": "Electronics",
        "stock": 18,
        "rating": 4.7,
        "reviews_count": 98,
        "is_featured": True
    },
    {
        "name": "Pro Performance Running Shoes",
        "description": "Engineered for maximum marathon comfort and responsiveness. Lightweight breathable mesh upper paired with high-rebound cushioning for high-impact running.",
        "price": 119.99,
        "old_price": 139.99,
        "image": "/static/images/products/running_shoes.svg",
        "category": "Footwear",
        "stock": 30,
        "rating": 4.6,
        "reviews_count": 87,
        "is_featured": True
    },
    {
        "name": "Ergonomic Water-Resistant Laptop Backpack",
        "description": "Designed for commuters and modern professionals. Features a padded 15.6-inch laptop compartment, hidden anti-theft pocket, built-in USB charging port, and water-repellent fabric.",
        "price": 59.99,
        "old_price": 79.99,
        "image": "/static/images/products/backpack.svg",
        "category": "Accessories",
        "stock": 45,
        "rating": 4.9,
        "reviews_count": 210,
        "is_featured": False
    },
    {
        "name": "Waterproof Portable Bluetooth Speaker",
        "description": "360-degree deep bass sound in a rugged IPX7 waterproof body. Ideal for outdoor adventures, pool parties, and home entertainment with up to 18 hours of continuous playback.",
        "price": 79.99,
        "old_price": 99.99,
        "image": "/static/images/products/speaker.svg",
        "category": "Audio",
        "stock": 12,
        "rating": 4.5,
        "reviews_count": 64,
        "is_featured": False
    },
    {
        "name": "RGB Mechanical Gaming Keyboard",
        "description": "Tactile hot-swappable mechanical switches with per-key customizable RGB backlighting, aircraft-grade aluminum top plate, and detachable Type-C braided cable.",
        "price": 109.99,
        "old_price": 129.99,
        "image": "/static/images/products/keyboard.svg",
        "category": "Electronics",
        "stock": 20,
        "rating": 4.8,
        "reviews_count": 175,
        "is_featured": True
    },
    {
        "name": "Classic Polarized Aviator Sunglasses",
        "description": "UV400 protection with HD polarized lenses that eliminate glare while preserving true color clarity. Handcrafted stainless steel golden frame with comfortable silicone nose pads.",
        "price": 39.99,
        "old_price": 49.99,
        "image": "/static/images/products/sunglasses.svg",
        "category": "Accessories",
        "stock": 50,
        "rating": 4.4,
        "reviews_count": 52,
        "is_featured": False
    },
    {
        "name": "Urban Minimalist Casual Sneakers",
        "description": "Versatile lifestyle sneakers crafted with premium full-grain leather, memory foam insoles, and durable non-slip rubber outsoles for all-day urban wear.",
        "price": 89.99,
        "old_price": 109.99,
        "image": "/static/images/products/sneakers.svg",
        "category": "Footwear",
        "stock": 22,
        "rating": 4.7,
        "reviews_count": 115,
        "is_featured": False
    },
    {
        "name": "Studio Quality USB Condenser Microphone",
        "description": "Plug-and-play cardioid pickup pattern microphone designed for podcasting, streaming, voiceovers, and gaming. Includes zero-latency monitoring and heavy-duty desktop stand.",
        "price": 129.99,
        "old_price": 159.99,
        "image": "/static/images/products/microphone.svg",
        "category": "Electronics",
        "stock": 14,
        "rating": 4.8,
        "reviews_count": 89,
        "is_featured": False
    },
    {
        "name": "Vacuum Insulated Stainless Steel Water Bottle",
        "description": "Double-wall copper vacuum insulation keeps drinks icy cold for 24 hours or piping hot for 12 hours. Sweat-free powder-coated finish with leakproof straw lid.",
        "price": 29.99,
        "old_price": 34.99,
        "image": "/static/images/products/water_bottle.svg",
        "category": "Accessories",
        "stock": 60,
        "rating": 4.9,
        "reviews_count": 310,
        "is_featured": False
    }
]

def seed():
    Product.objects.all().delete()
    print("Cleared existing products.")
    for data in products_data:
        p = Product.objects.create(**data)
        print(f"Created: {p.name} (${p.price})")
    print(f"Successfully seeded {len(products_data)} products!")

if __name__ == '__main__':
    seed()
