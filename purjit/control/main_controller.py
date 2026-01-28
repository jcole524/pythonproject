# control/main_controller.py
from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtWidgets import QApplication
import sys


class MainController(QObject):
    def __init__(self):
        super().__init__()
        self.current_window = None
        self.show_login()

    def show_login(self):
        """Show login window"""
        # Close current window if exists
        if self.current_window:
            self.current_window.close()
            self.current_window = None

        # Import here to avoid circular imports
        from control.logincontrol import LoginController
        self.login_controller = LoginController()
        self.login_controller.authenticated.connect(self.on_login_success)
        self.current_window = self.login_controller.view
        self.login_controller.show()

    def on_login_success(self, user_data):
        """Handle successful login"""
        self.login_controller.view.close()

        if user_data.get('is_admin'):
            self.show_admin_dashboard(user_data)
        else:
            self.show_user_menu(user_data)

    def show_admin_dashboard(self, admin_data):
        """Show admin dashboard"""
        from control.admincontrol import AdminController
        self.admin_controller = AdminController(admin_data)
        self.admin_controller.logged_out.connect(self.show_login)
        self.current_window = self.admin_controller.view
        self.admin_controller.show()

    def show_user_menu(self, user_data):
        """Show menu for regular user"""
        from control.menucontrol import MenuController
        self.menu_controller = MenuController(user_data)
        # You can add logout handling for menu if needed
        self.current_window = self.menu_controller.view
        self.menu_controller.show()