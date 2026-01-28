# control/appcontroller.py
from PyQt6.QtCore import QObject, pyqtSignal
from control.logincontrol import LoginController
from control.admincontrol import AdminController
from control.menucontrol import MenuController


class AppController(QObject):
    def __init__(self):
        super().__init__()
        self.login_controller = None
        self.admin_controller = None
        self.menu_controller = None
        self.show_login()

    def show_login(self):
        """Show login screen and clean up previous controller"""
        # Clean up any existing controllers
        self.cleanup_controllers()

        # Create new login controller
        self.login_controller = LoginController()
        self.login_controller.authenticated.connect(self.on_authenticated)
        self.current_controller = self.login_controller
        self.login_controller.show()

    def on_authenticated(self, user_data):
        """Handle successful authentication"""
        if user_data.get('is_admin'):
            self.show_admin_dashboard(user_data)
        else:
            self.show_menu(user_data)

    def show_admin_dashboard(self, admin_data):
        """Show admin dashboard"""
        # Clean up login controller
        if self.login_controller:
            self.login_controller.view.close()
            self.login_controller = None

        # Create admin controller
        self.admin_controller = AdminController(admin_data)
        self.admin_controller.logged_out.connect(self.show_login)
        self.current_controller = self.admin_controller
        self.admin_controller.show()

    def show_menu(self, user_data):
        """Show menu for regular user"""
        # Clean up login controller
        if self.login_controller:
            self.login_controller.view.close()
            self.login_controller = None

        # Create menu controller
        self.menu_controller = MenuController(user_data)
        # Add logout signal handling if menu controller has it
        if hasattr(self.menu_controller, 'logged_out'):
            self.menu_controller.logged_out.connect(self.show_login)
        self.current_controller = self.menu_controller
        self.menu_controller.show()

    def cleanup_controllers(self):
        """Clean up all controllers"""
        if self.admin_controller:
            self.admin_controller.view.close()
            self.admin_controller = None
        if self.menu_controller:
            self.menu_controller.view.close()
            self.menu_controller = None
        if self.login_controller:
            self.login_controller.view.close()
            self.login_controller = None