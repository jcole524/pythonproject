# model/loginmodel.py
import hashlib
from datetime import datetime
from mysql.connector import Error
from database.connection import DatabaseConnection


class LoginModel:
    def __init__(self):
        self.db = DatabaseConnection()

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()

    def authenticate(self, username, password):
        connection = self.db.get_connection()
        if not connection:
            return False, "Database connection failed"

        try:
            cursor = connection.cursor(dictionary=True)
            password_hash = self.hash_password(password)

            # Query to authenticate user
            query = """
                SELECT id, username, email, full_name, is_active, is_admin
                FROM users 
                WHERE username = %s AND password_hash = %s
            """
            cursor.execute(query, (username, password_hash))
            user = cursor.fetchone()

            if user:
                if not user['is_active']:
                    return False, "Account is deactivated"

                # Update last_login if column exists
                try:
                    cursor.execute(
                        "UPDATE users SET last_login = %s WHERE id = %s",
                        (datetime.now(), user['id'])
                    )
                    connection.commit()
                except Error as e:
                    print(f"⚠️ Could not update last_login: {e}")
                    # Continue even if update fails

                # Log login attempt
                self._log_login_attempt(cursor, user['id'], username, True)

                return True, user
            else:
                # Log failed attempt
                self._log_login_attempt(cursor, None, username, False)
                return False, "Invalid username or password"

        except Error as e:
            print(f"Authentication error: {e}")
            return False, "Authentication error occurred"
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def _log_login_attempt(self, cursor, user_id, username, success):
        try:
            query = "INSERT INTO login_history (user_id, username, success, login_time) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (user_id, username, success, datetime.now()))
        except Error as e:
            print(f"Error logging attempt: {e}")