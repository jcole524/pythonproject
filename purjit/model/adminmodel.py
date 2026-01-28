from mysql.connector import Error
from database.connection import DatabaseConnection


class AdminModel:
    """
    Data Access Layer - Pure getters only, no business logic
    Acts as a schema/interface to the database
    """
    def __init__(self):
        self.db = DatabaseConnection()

    # ========== ORDER QUERIES ==========

    def get_all_orders(self):
        """Get all orders from database"""
        connection = self.db.get_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT id, order_number, order_date, total_amount 
                FROM orders 
                ORDER BY order_date DESC
            """
            cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Error getting all orders: {e}")
            return []
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    def get_orders_after_date(self, start_date):
        """Get orders after a specific date"""
        connection = self.db.get_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT id, order_number, order_date, total_amount 
                FROM orders 
                WHERE order_date >= %s
                ORDER BY order_date DESC
            """
            cursor.execute(query, (start_date,))
            return cursor.fetchall()
        except Error as e:
            print(f"Error getting orders after date: {e}")
            return []
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    def get_orders_between_dates(self, start_date, end_date):
        """Get orders between two dates"""
        connection = self.db.get_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT id, order_number, order_date, total_amount 
                FROM orders 
                WHERE order_date BETWEEN %s AND %s
                ORDER BY order_date DESC
            """
            cursor.execute(query, (start_date, end_date))
            return cursor.fetchall()
        except Error as e:
            print(f"Error getting orders between dates: {e}")
            return []
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    # ========== ORDER ITEMS QUERIES ==========

    def get_order_items_by_order_id(self, order_id):
        """Get all items for a specific order"""
        connection = self.db.get_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT 
                    mi.name, 
                    oi.quantity,
                    mi.price,
                    oi.subtotal
                FROM order_items oi
                JOIN menu_items mi ON oi.menu_item_id = mi.id
                WHERE oi.order_id = %s
                ORDER BY oi.id
            """
            cursor.execute(query, (order_id,))
            return cursor.fetchall()
        except Error as e:
            print(f"Error getting order items: {e}")
            return []
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    def get_all_order_items_with_orders(self):
        """Get all order items joined with order information"""
        connection = self.db.get_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT 
                    oi.order_id,
                    oi.menu_item_id,
                    oi.quantity,
                    oi.subtotal,
                    mi.name as item_name,
                    mi.price,
                    o.order_date
                FROM order_items oi
                JOIN menu_items mi ON oi.menu_item_id = mi.id
                JOIN orders o ON oi.order_id = o.id
                ORDER BY o.order_date DESC
            """
            cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Error getting all order items with orders: {e}")
            return []
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    def get_order_items_after_date(self, start_date):
        """Get order items for orders after a specific date"""
        connection = self.db.get_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT 
                    oi.order_id,
                    oi.menu_item_id,
                    oi.quantity,
                    oi.subtotal,
                    mi.name as item_name,
                    mi.price,
                    o.order_date
                FROM order_items oi
                JOIN menu_items mi ON oi.menu_item_id = mi.id
                JOIN orders o ON oi.order_id = o.id
                WHERE o.order_date >= %s
                ORDER BY o.order_date DESC
            """
            cursor.execute(query, (start_date,))
            return cursor.fetchall()
        except Error as e:
            print(f"Error getting order items after date: {e}")
            return []
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    def get_order_items_between_dates(self, start_date, end_date):
        """Get order items for orders between two dates"""
        connection = self.db.get_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT 
                    oi.order_id,
                    oi.menu_item_id,
                    oi.quantity,
                    oi.subtotal,
                    mi.name as item_name,
                    mi.price,
                    o.order_date
                FROM order_items oi
                JOIN menu_items mi ON oi.menu_item_id = mi.id
                JOIN orders o ON oi.order_id = o.id
                WHERE o.order_date BETWEEN %s AND %s
                ORDER BY o.order_date DESC
            """
            cursor.execute(query, (start_date, end_date))
            return cursor.fetchall()
        except Error as e:
            print(f"Error getting order items between dates: {e}")
            return []
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    # ========== MENU ITEMS QUERIES ==========

    def get_all_menu_items(self):
        """Get all menu items with category information"""
        connection = self.db.get_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT 
                    mi.id,
                    mi.name,
                    mi.price,
                    mi.is_available,
                    mi.category_id,
                    c.name as category
                FROM menu_items mi
                LEFT JOIN categories c ON mi.category_id = c.id
                ORDER BY c.name, mi.name
            """
            cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Error getting menu items: {e}")
            return []
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    def get_menu_item_by_id(self, item_id):
        """Get a single menu item by ID"""
        connection = self.db.get_connection()
        if not connection:
            return None

        try:
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT 
                    mi.id,
                    mi.name,
                    mi.price,
                    mi.is_available,
                    mi.category_id,
                    c.name as category
                FROM menu_items mi
                LEFT JOIN categories c ON mi.category_id = c.id
                WHERE mi.id = %s
            """
            cursor.execute(query, (item_id,))
            return cursor.fetchone()
        except Error as e:
            print(f"Error getting menu item by ID: {e}")
            return None
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    # ========== MENU ITEM UPDATES (Still simple setters) ==========

    def set_menu_item_availability(self, item_id, is_available):
        """Set menu item availability status"""
        connection = self.db.get_connection()
        if not connection:
            return False

        try:
            cursor = connection.cursor()
            query = "UPDATE menu_items SET is_available = %s WHERE id = %s"
            cursor.execute(query, (is_available, item_id))
            connection.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Error setting menu item availability: {e}")
            return False
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()