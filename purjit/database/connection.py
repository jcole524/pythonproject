
import mysql.connector
from mysql.connector import Error, pooling
from database.config import DatabaseConfig


class DatabaseConnection:
    _connection_pool = None

    @classmethod
    def initialize_pool(cls):
        try:
            cls._connection_pool = pooling.MySQLConnectionPool(
                pool_name=DatabaseConfig.POOL_NAME,
                pool_size=DatabaseConfig.POOL_SIZE,
                **DatabaseConfig.get_config()
            )
            return True
        except Error as e:
            print(f"Error initializing pool: {e}")
            return False

    @classmethod
    def get_connection(cls):
        try:
            if cls._connection_pool is None:
                cls.initialize_pool()
            return cls._connection_pool.get_connection()
        except Error as e:
            print(f"Error getting connection: {e}")
            return None

    @classmethod
    def test_connection(cls):
        connection = cls.get_connection()
        if connection and connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            cursor.close()
            connection.close()
            print(f"✓ Connected to MySQL: {version[0]}")
            return True
        return False