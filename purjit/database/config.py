"""Database Configuration"""


class DatabaseConfig:
    HOST = 'localhost'
    USER = 'root'
    PASSWORD = ''
    DATABASE = 'deal_or_noodle'
    PORT = 3306
    POOL_NAME = 'deal_or_noodle_pool'
    POOL_SIZE = 5

    @classmethod
    def get_config(cls):
        return {
            'host': cls.HOST,
            'user': cls.USER,
            'password': cls.PASSWORD,
            'database': cls.DATABASE,
            'port': cls.PORT
        }