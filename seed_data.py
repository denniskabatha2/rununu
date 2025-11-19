from app import app, db
from models import Product, ProductSpecification

def seed_database():
    with app.app_context():
        if Product.query.first():
            print("Database already seeded!")
            return
        
        products_data = [
            {
                "brand": "Xiaomi",
                "model": "Xiaomi 14 Pro",
                "price": 116099.00,
                "stock_quantity": 50,
                "description": "Flagship smartphone with Snapdragon 8 Gen 3 processor and Leica camera system.",
                "image_url": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=400",
                "specs": {
                    "screen_size": "6.73 inches",
                    "screen_resolution": "3200 x 1440",
                    "display_type": "AMOLED",
                    "refresh_rate": "120Hz",
                    "processor": "Snapdragon 8 Gen 3",
                    "ram": "12GB",
                    "storage": "256GB",
                    "rear_camera": "50MP + 50MP + 50MP",
                    "front_camera": "32MP",
                    "battery_capacity": "4880mAh",
                    "charging_speed": "120W Fast Charging",
                    "has_5g": True,
                    "operating_system": "Android 14",
                    "weight": "219g"
                }
            },
            {
                "brand": "Samsung",
                "model": "Galaxy S24 Ultra",
                "price": 154799.00,
                "stock_quantity": 35,
                "description": "Premium flagship with S Pen, 200MP camera, and titanium frame.",
                "image_url": "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=400",
                "specs": {
                    "screen_size": "6.8 inches",
                    "screen_resolution": "3120 x 1440",
                    "display_type": "Dynamic AMOLED 2X",
                    "refresh_rate": "120Hz",
                    "processor": "Snapdragon 8 Gen 3",
                    "ram": "12GB",
                    "storage": "512GB",
                    "rear_camera": "200MP + 50MP + 12MP + 10MP",
                    "front_camera": "12MP",
                    "battery_capacity": "5000mAh",
                    "charging_speed": "45W Fast Charging",
                    "has_5g": True,
                    "operating_system": "Android 14",
                    "weight": "233g"
                }
            },
            {
                "brand": "Nothing",
                "model": "Nothing Phone (2)",
                "price": 77399.00,
                "stock_quantity": 60,
                "description": "Unique design with Glyph Interface lighting and clean Android experience.",
                "image_url": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=400",
                "specs": {
                    "screen_size": "6.7 inches",
                    "screen_resolution": "2412 x 1080",
                    "display_type": "OLED",
                    "refresh_rate": "120Hz",
                    "processor": "Snapdragon 8+ Gen 1",
                    "ram": "12GB",
                    "storage": "256GB",
                    "rear_camera": "50MP + 50MP",
                    "front_camera": "32MP",
                    "battery_capacity": "4700mAh",
                    "charging_speed": "45W Fast Charging",
                    "has_5g": True,
                    "operating_system": "Nothing OS 2.0",
                    "weight": "201g"
                }
            },
            {
                "brand": "Nubia",
                "model": "RedMagic 9 Pro",
                "price": 103199.00,
                "stock_quantity": 40,
                "description": "Gaming powerhouse with active cooling and RGB lighting.",
                "image_url": "https://images.unsplash.com/photo-1585060544812-6b45742d762f?w=400",
                "specs": {
                    "screen_size": "6.8 inches",
                    "screen_resolution": "2480 x 1116",
                    "display_type": "AMOLED",
                    "refresh_rate": "120Hz",
                    "processor": "Snapdragon 8 Gen 3",
                    "ram": "16GB",
                    "storage": "512GB",
                    "rear_camera": "50MP + 50MP + 2MP",
                    "front_camera": "16MP",
                    "battery_capacity": "6500mAh",
                    "charging_speed": "80W Fast Charging",
                    "has_5g": True,
                    "operating_system": "Android 14",
                    "weight": "229g"
                }
            },
            {
                "brand": "Oppo",
                "model": "Find X7 Ultra",
                "price": 122549.00,
                "stock_quantity": 45,
                "description": "Photography flagship with Hasselblad quad-camera system.",
                "image_url": "https://images.unsplash.com/photo-1574944985070-8f3ebc6b79d2?w=400",
                "specs": {
                    "screen_size": "6.82 inches",
                    "screen_resolution": "3168 x 1440",
                    "display_type": "AMOLED",
                    "refresh_rate": "120Hz",
                    "processor": "Snapdragon 8 Gen 3",
                    "ram": "16GB",
                    "storage": "512GB",
                    "rear_camera": "50MP + 50MP + 50MP + 50MP",
                    "front_camera": "32MP",
                    "battery_capacity": "5000mAh",
                    "charging_speed": "100W Fast Charging",
                    "has_5g": True,
                    "operating_system": "ColorOS 14",
                    "weight": "221g"
                }
            },
            {
                "brand": "Xiaomi",
                "model": "Redmi Note 13 Pro",
                "price": 45149.00,
                "stock_quantity": 80,
                "description": "Mid-range value champion with 200MP camera and AMOLED display.",
                "image_url": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=400",
                "specs": {
                    "screen_size": "6.67 inches",
                    "screen_resolution": "2400 x 1080",
                    "display_type": "AMOLED",
                    "refresh_rate": "120Hz",
                    "processor": "Snapdragon 7s Gen 2",
                    "ram": "8GB",
                    "storage": "256GB",
                    "rear_camera": "200MP + 8MP + 2MP",
                    "front_camera": "16MP",
                    "battery_capacity": "5000mAh",
                    "charging_speed": "67W Fast Charging",
                    "has_5g": True,
                    "operating_system": "Android 13",
                    "weight": "199g"
                }
            },
            {
                "brand": "Samsung",
                "model": "Galaxy A54 5G",
                "price": 58049.00,
                "stock_quantity": 70,
                "description": "Reliable mid-ranger with excellent camera and long battery life.",
                "image_url": "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=400",
                "specs": {
                    "screen_size": "6.4 inches",
                    "screen_resolution": "2340 x 1080",
                    "display_type": "Super AMOLED",
                    "refresh_rate": "120Hz",
                    "processor": "Exynos 1380",
                    "ram": "8GB",
                    "storage": "128GB",
                    "rear_camera": "50MP + 12MP + 5MP",
                    "front_camera": "32MP",
                    "battery_capacity": "5000mAh",
                    "charging_speed": "25W Fast Charging",
                    "has_5g": True,
                    "operating_system": "Android 13",
                    "weight": "202g"
                }
            },
            {
                "brand": "Oppo",
                "model": "Reno 11 5G",
                "price": 64499.00,
                "stock_quantity": 55,
                "description": "Sleek design with portrait photography excellence.",
                "image_url": "https://images.unsplash.com/photo-1574944985070-8f3ebc6b79d2?w=400",
                "specs": {
                    "screen_size": "6.7 inches",
                    "screen_resolution": "2412 x 1080",
                    "display_type": "AMOLED",
                    "refresh_rate": "120Hz",
                    "processor": "MediaTek Dimensity 8200",
                    "ram": "12GB",
                    "storage": "256GB",
                    "rear_camera": "50MP + 32MP + 8MP",
                    "front_camera": "32MP",
                    "battery_capacity": "4800mAh",
                    "charging_speed": "67W Fast Charging",
                    "has_5g": True,
                    "operating_system": "ColorOS 14",
                    "weight": "184g"
                }
            }
        ]
        
        for product_data in products_data:
            specs_data = product_data.pop("specs")
            
            product = Product(**product_data)
            db.session.add(product)
            db.session.flush()
            
            specs = ProductSpecification(product_id=product.id, **specs_data)
            db.session.add(specs)
        
        db.session.commit()
        print(f"Successfully seeded {len(products_data)} products!")

if __name__ == "__main__":
    seed_database()
