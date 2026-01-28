from mysql.connector import Error
from database.connection import DatabaseConnection
import datetime


class MenuModel:
    def __init__(self):
        print("🔄 Initializing MenuModel...")
        self.db = DatabaseConnection()

    def get_categories(self):
        print("🔄 Getting categories from database...")
        connection = self.db.get_connection()
        if not connection:
            print("❌ No database connection")
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM categories ORDER BY id")
            categories = cursor.fetchall()
            print(f"✅ Found {len(categories)} categories")
            return categories
        except Error as e:
            print(f"❌ Error fetching categories: {e}")
            return []
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def get_menu_items_by_category(self, category_id):
        print(f"🔄 Getting menu items for category {category_id}...")
        connection = self.db.get_connection()
        if not connection:
            print("❌ No database connection")
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT id, category_id, name, description, price, image_path, is_available 
                FROM menu_items
                WHERE category_id = %s AND is_available = 1
                ORDER BY id
            """
            cursor.execute(query, (category_id,))
            items = cursor.fetchall()

            print(f"✅ Found {len(items)} items in database")

            # Remove duplicates by 'id'
            unique_items = []
            seen_ids = set()
            for item in items:
                if item['id'] not in seen_ids:
                    seen_ids.add(item['id'])
                    unique_items.append(item)

            print(f"✅ {len(unique_items)} unique items after deduplication")

            # Assign default descriptions if missing and check image_path
            for item in unique_items:
                if not item.get('description'):
                    item['description'] = self._get_default_description(item['name'], item['category_id'])
                if not item.get('image_path'):
                    item['image_path'] = None

            return unique_items

        except Error as e:
            print(f"❌ Error fetching menu items: {e}")
            import traceback
            traceback.print_exc()
            return []
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def _get_default_description(self, item_name, category_id):
        descriptions = {
            1: {  # Noodles
                'default': 'Delicious noodles prepared with fresh ingredients and authentic flavors.',
                'Classic Pancit Canton': 'Stir-fried noodles with vegetables and meat.',
                'Beef Mami': 'Hot noodle soup with tender beef.',
                'Seafood Palabok': 'Rice noodles with shrimp sauce and toppings.',
                'Spicy Ramen': 'Japanese-style spicy noodle soup.'
            },
            2: {  # Rice Meals
                'default': 'Satisfying rice meals served with perfectly cooked rice and flavorful toppings.',
                'Chicken Adobo Rice': 'Filipino classic with steamed rice.',
                'Pork Sisig Rice': 'Sizzling pork sisig with garlic rice.',
                'Beef Tapa Rice': 'Marinated beef with garlic rice and egg.',
                'Fried Chicken Rice': 'Crispy fried chicken with java rice.'
            },
            3: {  # Appetizers
                'default': 'Perfect starters to complement your meal.',
                'Spring Rolls (5pcs)': 'Crispy vegetable spring rolls.',
                'Chicken Wings (6pcs)': 'Spicy buffalo wings.',
                'Calamares': 'Fried squid rings with garlic mayo.'
            },
            4: {  # Drinks
                'default': 'Refreshing beverages to quench your thirst.',
                'Iced Tea': 'Refreshing lemon iced tea.',
                'Soda': 'Assorted soft drinks.',
                'Fresh Juice': 'Seasonal fruit juice.',
                'Bottled Water': 'Pure mineral water.'
            },
            5: {  # Desserts
                'default': 'Sweet treats to end your meal perfectly.',
                'Halo-Halo': 'Filipino shaved ice dessert.',
                'Leche Flan': 'Creamy caramel custard.',
                'Turon': 'Fried banana spring rolls.'
            }
        }
        category_desc = descriptions.get(category_id, {})
        return category_desc.get(item_name, category_desc.get('default', 'Delicious menu item from Deal or Noodle!'))

    def save_order_to_db(self, cart_items, total_amount):
        """Save order to database and return order number - FIXED"""
        connection = self.db.get_connection()
        if not connection:
            return None

        try:
            cursor = connection.cursor(dictionary=True)
            current_time = datetime.datetime.now()

            # FIX: Get next order number from database
            cursor.execute("SELECT MAX(order_number) as max_order FROM orders")
            result = cursor.fetchone()

            if result and result['max_order'] is not None:
                try:
                    max_order = int(result['max_order'])
                    order_number = max_order + 1
                except (ValueError, TypeError):
                    order_number = 1000
            else:
                order_number = 1000

            print(f"📊 Generated order number: {order_number}")

            # Insert order WITHOUT status column
            order_query = """
                INSERT INTO orders (order_number, total_amount, order_date, created_at)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(order_query, (order_number, total_amount, current_time, current_time))

            order_id = cursor.lastrowid

            # Insert order items
            for item in cart_items:
                item_query = """
                    INSERT INTO order_items (order_id, menu_item_id, quantity, price, subtotal)
                    VALUES (%s, %s, %s, %s, %s)
                """
                subtotal = item['price'] * item['quantity']
                cursor.execute(item_query, (order_id, item['id'], item['quantity'], item['price'], subtotal))

            connection.commit()
            print(f"✅ Order #{order_number} saved to database!")
            return order_number

        except Exception as e:
            print(f"❌ Error saving order to database: {e}")
            import traceback
            traceback.print_exc()
            connection.rollback()
            return None
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def get_next_order_number(self):
        """Get the next order number from database"""
        connection = self.db.get_connection()
        if not connection:
            return 1000

        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT MAX(order_number) as max_order FROM orders")
            result = cursor.fetchone()

            if result and result['max_order']:
                return result['max_order'] + 1
            else:
                return 1000

        except Error as e:
            print(f"Error getting next order number: {e}")
            return 1000
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()