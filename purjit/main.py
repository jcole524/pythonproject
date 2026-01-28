# main.py
from PyQt6.QtWidgets import QApplication
import sys

from database.connection import DatabaseConnection
from control.logincontrol import LoginController


def main():
    """Main application function"""
    print("=" * 60)
    print(" " * 15 + "Deal or Noodle - Login System")
    print("=" * 60)

    # Test database connection
    print("\n[1/3] Testing database connection...")
    if not DatabaseConnection.test_connection():
        print("\n✗ SETUP FAILED!")
        print("Please ensure:")
        print("  1. MySQL server is running")
        print("  2. Database credentials in database/config.py are correct")
        print("  3. Run database/schema.sql in MySQL first")
        return

    # Initialize connection pool
    print("\n[2/3] Initializing connection pool...")
    DatabaseConnection.initialize_pool()

    # Create application
    print("\n[3/3] Starting application...")
    app = QApplication(sys.argv)

    # Create ONLY the login controller
    login_controller = LoginController()
    login_controller.show()

    print("\n" + "=" * 60)
    print("✓ Application started successfully!")
    print("\nTest Credentials:")
    print("  • Username: admin    | Password: admin123")
    print("  • Username: jjean    | Password: password123")
    print("  • Username: demo     | Password: demo123")
    print("=" * 60 + "\n")

    # Run application
    sys.exit(app.exec())


if __name__ == "__main__":
    main()