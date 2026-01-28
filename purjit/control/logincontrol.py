from PyQt6.QtCore import QObject
from model.loginmodel import LoginModel
from view.loginview import LoginView


class LoginController(QObject):
    _admin_instance = None  # Class variable to track admin instance
    _menu_instance = None  # Class variable to track menu instance

    def __init__(self):
        super().__init__()
        self.model = LoginModel()
        self.view = LoginView()

        # Connect signals
        self.view.login_attempted.connect(self.handle_login)

    def handle_login(self, username, password):
        """Handle login attempt"""
        if not username or not password:
            self.view.show_error("Please enter both username and password")
            return

        # Disable login button during authentication
        self.view.set_login_enabled(False)

        # Authenticate
        success, result = self.model.authenticate(username, password)

        if success:
            print(f"✓ Authentication successful for: {result['full_name']}")
            print(f"  User ID: {result['id']}, Is Admin: {result.get('is_admin', False)}")

            # Close login window
            self.view.close()

            # Check if user is admin
            if result.get('is_admin'):
                print(f"✅ Opening Admin Dashboard...")
                self.show_admin_dashboard(result)
            else:
                print(f"✅ Opening User Menu...")
                self.show_user_menu(result)
        else:
            print(f"✗ Authentication failed: {result}")
            self.view.show_error(result)
            self.view.set_login_enabled(True)

    def show_admin_dashboard(self, admin_data):
        """Show admin dashboard without importing at top level"""
        try:
            # Import here to break circular dependency
            from control.admincontrol import AdminController

            # Check if admin dashboard already exists
            if LoginController._admin_instance is None:
                print(f"Creating NEW AdminController for: {admin_data['full_name']}")
                LoginController._admin_instance = AdminController(admin_data)
                # Connect cleanup when window is closed
                LoginController._admin_instance.view.destroyed.connect(
                    lambda: self._cleanup_admin_instance()
                )
            else:
                print(f"⚠️ Admin dashboard already exists. Bringing to front.")
                # Update admin data if needed
                LoginController._admin_instance.admin_data = admin_data
                # Bring to front
                LoginController._admin_instance.view.raise_()
                LoginController._admin_instance.view.activateWindow()

            LoginController._admin_instance.show()

        except Exception as e:
            print(f"❌ Error creating AdminController: {e}")
            import traceback
            traceback.print_exc()

    def show_user_menu(self, user_data):
        """Show menu for regular user without importing at top level"""
        try:
            # Import here to break circular dependency
            from control.menucontrol import MenuController

            # Check if menu already exists
            if LoginController._menu_instance is None:
                print(f"Creating NEW MenuController for: {user_data['full_name']}")
                LoginController._menu_instance = MenuController(user_data)
                # Connect cleanup when window is closed
                LoginController._menu_instance.view.destroyed.connect(
                    lambda: self._cleanup_menu_instance()
                )
            else:
                print(f"⚠️ Menu already exists. Bringing to front.")
                # Update user data if needed
                LoginController._menu_instance.user_data = user_data
                # Bring to front
                LoginController._menu_instance.view.raise_()
                LoginController._menu_instance.view.activateWindow()

            LoginController._menu_instance.show()

        except Exception as e:
            print(f"❌ Error creating MenuController: {e}")
            import traceback
            traceback.print_exc()

    def _cleanup_admin_instance(self):
        """Clean up admin instance when window is closed"""
        LoginController._admin_instance = None
        print("✅ Admin dashboard closed and cleaned up")

    def _cleanup_menu_instance(self):
        """Clean up menu instance when window is closed"""
        LoginController._menu_instance = None
        print("✅ Menu closed and cleaned up")

    def show(self):
        """Show login view"""
        self.view.show()