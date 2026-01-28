from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QLabel,
                             QLineEdit, QPushButton, QApplication, QSizePolicy)
from PyQt6.QtCore import Qt, pyqtSignal, QTimer
from PyQt6.QtGui import QPixmap, QFont
import os
import sys


class LoginView(QMainWindow):
    login_attempted = pyqtSignal(str, str)  # username, password

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        # Window settings
        self.setWindowTitle("Deal or Noodle - Login")
        self.setFixedSize(500, 650)  # Increased height to accommodate error message

        # Set background color
        self.setStyleSheet("""
            QMainWindow {
                background-color: #F7F0E6;
            }
        """)

        # Main widget
        main_widget = QWidget()
        main_widget.setObjectName("mainWidget")
        self.setCentralWidget(main_widget)

        # Main layout
        main_layout = QVBoxLayout(main_widget)
        main_layout.setContentsMargins(40, 40, 40, 30)
        main_layout.setSpacing(15)  # Reduced spacing

        # Logo - Fixed size
        logo_container = QWidget()
        logo_container.setFixedHeight(200)
        logo_layout = QVBoxLayout(logo_container)
        logo_layout.setContentsMargins(0, 0, 0, 0)

        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_label.setFixedHeight(180)

        # Try to load logo
        logo_path = os.path.join(os.path.dirname(__file__), "he.png")
        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            scaled_pixmap = pixmap.scaled(180, 180, Qt.AspectRatioMode.KeepAspectRatio,
                                          Qt.TransformationMode.SmoothTransformation)
            logo_label.setPixmap(scaled_pixmap)
        else:
            logo_label.setText("🍜")
            logo_label.setStyleSheet("font-size: 80px; color: #8B4513;")

        logo_layout.addWidget(logo_label)
        main_layout.addWidget(logo_container)

        # Error label - Fixed container
        error_container = QWidget()
        error_container.setFixedHeight(60)  # Fixed height for error container
        error_container.setVisible(False)
        error_container.setObjectName("errorContainer")

        error_layout = QVBoxLayout(error_container)
        error_layout.setContentsMargins(0, 0, 0, 0)

        self.error_label = QLabel()
        self.error_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.error_label.setWordWrap(True)
        self.error_label.setStyleSheet("""
            color: #D32F2F;
            background-color: #FFEBEE;
            border: 1px solid #FFCDD2;
            border-radius: 6px;
            padding: 10px 15px;
            font-size: 13px;
            font-weight: 500;
            margin: 0;
        """)

        error_layout.addWidget(self.error_label)
        main_layout.addWidget(error_container)
        self.error_container = error_container

        # Login Form Container
        form_container = QWidget()
        form_container.setFixedHeight(250)  # Fixed height for form
        form_layout = QVBoxLayout(form_container)
        form_layout.setContentsMargins(0, 0, 0, 0)
        form_layout.setSpacing(10)

        # Username Section
        username_section = QWidget()
        username_section.setFixedHeight(80)
        username_layout = QVBoxLayout(username_section)
        username_layout.setContentsMargins(0, 0, 0, 0)
        username_layout.setSpacing(5)

        username_label = QLabel("Username")
        username_label.setStyleSheet("""
            font-weight: 500;
            color: #6B3410;
            font-size: 14px;
        """)
        username_layout.addWidget(username_label)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setFixedHeight(45)
        self.username_input.setStyleSheet("""
            QLineEdit {
                border: 2px solid #D4B896;
                border-radius: 8px;
                padding: 10px 15px;
                font-size: 14px;
                background-color: white;
                color: #6B3410;
            }
            QLineEdit:focus {
                border: 2px solid #8B4513;
            }
        """)
        self.username_input.returnPressed.connect(self.on_login_clicked)
        username_layout.addWidget(self.username_input)

        form_layout.addWidget(username_section)

        # Password Section
        password_section = QWidget()
        password_section.setFixedHeight(80)
        password_layout = QVBoxLayout(password_section)
        password_layout.setContentsMargins(0, 0, 0, 0)
        password_layout.setSpacing(5)

        password_label = QLabel("Password")
        password_label.setStyleSheet("""
            font-weight: 500;
            color: #6B3410;
            font-size: 14px;
        """)
        password_layout.addWidget(password_label)

        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setFixedHeight(45)
        self.password_input.setStyleSheet("""
            QLineEdit {
                border: 2px solid #D4B896;
                border-radius: 8px;
                padding: 10px 15px;
                font-size: 14px;
                background-color: white;
                color: #6B3410;
            }
            QLineEdit:focus {
                border: 2px solid #8B4513;
            }
        """)
        self.password_input.returnPressed.connect(self.on_login_clicked)
        password_layout.addWidget(self.password_input)

        form_layout.addWidget(password_section)

        # Login Button Section
        button_section = QWidget()
        button_section.setFixedHeight(70)
        button_layout = QVBoxLayout(button_section)
        button_layout.setContentsMargins(0, 10, 0, 0)

        self.login_btn = QPushButton("LOGIN")
        self.login_btn.setFixedHeight(50)
        self.login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.login_btn.setStyleSheet("""
            QPushButton {
                background-color: #8B4513;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 16px;
                font-weight: 600;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background-color: #6B3410;
            }
            QPushButton:pressed {
                background-color: #5A2A0A;
            }
            QPushButton:disabled {
                background-color: #D4B896;
                color: #A88C6C;
            }
        """)
        self.login_btn.clicked.connect(self.on_login_clicked)
        button_layout.addWidget(self.login_btn)

        form_layout.addWidget(button_section)
        main_layout.addWidget(form_container)

        # Test credentials hint
        credentials_label = QLabel("IG:jnnslvthwrld")
        credentials_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        credentials_label.setStyleSheet("""
            font-size: 12px;
            color: #A88C6C;
            font-style: italic;
            margin-top: 5px;
        """)
        credentials_label.setFixedHeight(20)
        main_layout.addWidget(credentials_label)

        # Footer
        footer_label = QLabel("© 2025 Deal or Noodle")
        footer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer_label.setStyleSheet("""
            font-size: 11px;
            color: #A88C6C;
            margin-top: 10px;
        """)
        footer_label.setFixedHeight(20)
        main_layout.addWidget(footer_label)

        # Add stretch to ensure proper spacing
        main_layout.addStretch()

    def on_login_clicked(self):
        """Handle login button click"""
        username = self.username_input.text().strip()
        password = self.password_input.text()

        # Clear any previous error
        self.hide_error()

        # Validate input
        if not username:
            self.show_error("Please enter your username")
            self.username_input.setFocus()
            return
        if not password:
            self.show_error("Please enter your password")
            self.password_input.setFocus()
            return

        self.login_attempted.emit(username, password)

    def show_error(self, message):
        """Show error message with animation"""
        # Set error text
        self.error_label.setText(f"⚠️ {message}")

        # Show error container with animation
        self.error_container.setVisible(True)

        # Apply shake effect to the whole window
        self.apply_shake_effect()

        # Clear error after 5 seconds
        QTimer.singleShot(5000, self.hide_error)

    def hide_error(self):
        """Hide error message"""
        self.error_container.setVisible(False)
        self.error_label.setText("")

    def apply_shake_effect(self):
        """Apply subtle shake effect to window"""
        original_pos = self.pos()

        # Create animation sequence
        positions = [
            (original_pos.x() + 3, original_pos.y()),
            (original_pos.x() - 3, original_pos.y()),
            (original_pos.x() + 3, original_pos.y()),
            (original_pos.x() - 3, original_pos.y()),
            (original_pos.x(), original_pos.y())
        ]

        # Animate through positions
        for i, (x, y) in enumerate(positions):
            QTimer.singleShot(i * 50, lambda x=x, y=y: self.move(x, y))

        # Return to original position
        QTimer.singleShot(len(positions) * 50, lambda: self.move(original_pos.x(), original_pos.y()))

    def set_login_enabled(self, enabled):
        """Enable or disable login controls"""
        self.login_btn.setEnabled(enabled)
        self.username_input.setEnabled(enabled)
        self.password_input.setEnabled(enabled)

        if not enabled:
            self.login_btn.setText("PLEASE WAIT...")
            # Add spinner or loading indicator
            self.login_btn.setStyleSheet("""
                QPushButton {
                    background-color: #D4B896;
                    color: #A88C6C;
                    border: none;
                    border-radius: 8px;
                    font-size: 16px;
                    font-weight: 600;
                    letter-spacing: 1px;
                }
            """)
        else:
            self.login_btn.setText("LOGIN")
            self.login_btn.setStyleSheet("""
                QPushButton {
                    background-color: #8B4513;
                    color: white;
                    border: none;
                    border-radius: 8px;
                    font-size: 16px;
                    font-weight: 600;
                    letter-spacing: 1px;
                }
                QPushButton:hover {
                    background-color: #6B3410;
                }
                QPushButton:pressed {
                    background-color: #5A2A0A;
                }
            """)

    def clear_inputs(self):
        """Clear all input fields"""
        self.username_input.clear()
        self.password_input.clear()
        self.hide_error()

    def keyPressEvent(self, event):
        """Handle keyboard events"""
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        elif event.key() == Qt.Key.Key_Return or event.key() == Qt.Key.Key_Enter:
            self.on_login_clicked()
        else:
            super().keyPressEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Set application font
    font = QFont("Segoe UI", 10)
    app.setFont(font)

    view = LoginView()


    # Test error display
    def test_error():
        view.show_error("This is a test error message for invalid credentials!")


    # Show error after 2 seconds for testing
    QTimer.singleShot(2000, test_error)

    view.login_attempted.connect(lambda u, p: print(f"Login attempt: {u}"))
    view.show()
    sys.exit(app.exec())