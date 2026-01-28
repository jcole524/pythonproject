import os
import sys

# Add parent directory to path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton, QScrollArea, QFrame,
                             QDialog, QSpinBox, QTableWidget, QTableWidgetItem,
                             QHeaderView, QMessageBox)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap

# Try to import MenuModel - handle both cases
try:
    from model.menumodel import MenuModel

    print("✅ Successfully imported MenuModel")
except ImportError:
    # Create a stub if import fails
    class MenuModel:
        def __init__(self):
            print("⚠️ Using MenuModel stub")

        def save_order_to_db(self, cart_items, total_amount):
            import datetime
            order_number = f"STUB{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}"
            print(f"📦 Stub: Order #{order_number} saved (stub)")
            return order_number

        def get_categories(self):
            return []

        def get_menu_items_by_category(self, category_id):
            return []


class ItemPreviewDialog(QDialog):
    """Dialog for previewing menu item before adding to cart"""
    item_confirmed = pyqtSignal(dict, int)

    def __init__(self, item_data, parent=None):
        super().__init__(parent)
        self.item_data = item_data
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Item Preview")
        self.setFixedSize(500, 650)
        self.setStyleSheet("background-color: #F9F3E8;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Image
        img_label = QLabel()
        img_label.setFixedSize(400, 300)
        img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        category_styles = {
            1: {"icon": "🍜", "color": "#8B4513"},
            2: {"icon": "🍚", "color": "#CD853F"},
            3: {"icon": "🍤", "color": "#F4A460"},
            4: {"icon": "🥤", "color": "#48D1CC"},
            5: {"icon": "🍰", "color": "#FFB6C1"}
        }

        cat_id = self.item_data.get('category_id', 1)
        style = category_styles.get(cat_id, category_styles[1])

        img_label.setStyleSheet(
            f"QLabel {{ background-color: {style['color']}; border-radius: 15px; color: white; font-size: 72px; }}")

        if self.item_data.get('image_path'):
            pixmap = QPixmap(self.item_data['image_path'])
            if not pixmap.isNull():
                img_label.setPixmap(pixmap.scaled(400, 300, Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                                                  Qt.TransformationMode.SmoothTransformation))
            else:
                img_label.setText(style['icon'])
        else:
            img_label.setText(style['icon'])

        layout.addWidget(img_label, alignment=Qt.AlignmentFlag.AlignCenter)

        name_label = QLabel(self.item_data['name'])
        name_label.setWordWrap(True)
        name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        name_label.setStyleSheet("QLabel { color: #6B3410; font-size: 24px; font-weight: bold; }")
        layout.addWidget(name_label)

        desc_text = self.item_data.get('description', 'Delicious menu item from Deal or Noodle!')
        desc_label = QLabel(desc_text)
        desc_label.setWordWrap(True)
        desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        desc_label.setStyleSheet("QLabel { color: #8B4513; font-size: 14px; padding: 10px; }")
        layout.addWidget(desc_label)

        price_label = QLabel(f"₱{self.item_data['price']:.2f}")
        price_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        price_label.setStyleSheet("QLabel { color: #6B3410; font-size: 28px; font-weight: bold; }")
        layout.addWidget(price_label)

        # Quantity selector with +/- buttons
        qty_widget = QWidget()
        qty_layout = QHBoxLayout(qty_widget)
        qty_layout.setSpacing(10)
        qty_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        qty_label = QLabel("Quantity:")
        qty_label.setStyleSheet("QLabel { color: #6B3410; font-size: 16px; font-weight: bold; }")
        qty_layout.addWidget(qty_label)

        # Minus button
        minus_btn = QPushButton("−")
        minus_btn.setFixedSize(40, 40)
        minus_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        minus_btn.setStyleSheet("""
            QPushButton {
                background-color: #D4B896; 
                color: #6B3410; 
                border: none;
                border-radius: 20px; 
                font-size: 24px; 
                font-weight: bold;
            }
            QPushButton:hover { background-color: #C4A886; }
            QPushButton:pressed { background-color: #B49876; }
        """)
        minus_btn.clicked.connect(self.decrease_quantity)
        qty_layout.addWidget(minus_btn)

        # Quantity display
        self.quantity_label = QLabel("1")
        self.quantity_label.setFixedWidth(50)
        self.quantity_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.quantity_label.setStyleSheet("""
            QLabel {
                color: #6B3410; 
                font-size: 20px; 
                font-weight: bold;
                background-color: #F5F5F5;
                border-radius: 8px;
                padding: 8px;
            }
        """)
        qty_layout.addWidget(self.quantity_label)

        # Plus button
        plus_btn = QPushButton("+")
        plus_btn.setFixedSize(40, 40)
        plus_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        plus_btn.setStyleSheet("""
            QPushButton {
                background-color: #6B3410; 
                color: white; 
                border: none;
                border-radius: 20px; 
                font-size: 24px; 
                font-weight: bold;
            }
            QPushButton:hover { background-color: #8B4513; }
            QPushButton:pressed { background-color: #5A2A0A; }
        """)
        plus_btn.clicked.connect(self.increase_quantity)
        qty_layout.addWidget(plus_btn)

        layout.addWidget(qty_widget)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedSize(180, 50)
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #D4B896; color: #6B3410; border: none;
                border-radius: 25px; font-size: 16px; font-weight: bold;
            }
            QPushButton:hover { background-color: #C4A886; }
        """)
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(cancel_btn)

        confirm_btn = QPushButton("Add to Cart")
        confirm_btn.setFixedSize(180, 50)
        confirm_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        confirm_btn.setStyleSheet("""
            QPushButton {
                background-color: #6B3410; color: white; border: none;
                border-radius: 25px; font-size: 16px; font-weight: bold;
            }
            QPushButton:hover { background-color: #8B4513; }
        """)
        confirm_btn.clicked.connect(self.on_confirm)
        btn_layout.addWidget(confirm_btn)

        layout.addLayout(btn_layout)

    def increase_quantity(self):
        current = int(self.quantity_label.text())
        if current < 99:
            self.quantity_label.setText(str(current + 1))

    def decrease_quantity(self):
        current = int(self.quantity_label.text())
        if current > 1:
            self.quantity_label.setText(str(current - 1))

    def on_confirm(self):
        quantity = int(self.quantity_label.text())
        self.item_confirmed.emit(self.item_data, quantity)
        self.accept()


class CheckoutDialog(QDialog):
    """Dialog for checkout confirmation with table layout"""
    order_confirmed = pyqtSignal(list)

    def __init__(self, cart_items, parent=None):
        super().__init__(parent)
        self.cart_items = [item.copy() for item in cart_items]
        self.parent_view = parent
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Checkout Confirmation")
        self.setFixedSize(900, 700)
        self.setStyleSheet("background-color: #F9F3E8;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        title = QLabel("Order Summary")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("QLabel { color: #6B3410; font-size: 28px; font-weight: bold; margin-bottom: 10px; }")
        layout.addWidget(title)

        # White box container for the table
        table_container = QFrame()
        table_container.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 2px solid #D4B896;
                border-radius: 15px;
            }
        """)
        container_layout = QVBoxLayout(table_container)
        container_layout.setContentsMargins(0, 0, 0, 0)
        container_layout.setSpacing(0)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Item", "Price", "Quantity", "Subtotal", "Remove"])

        # Remove scrollbars
        self.table.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        # Set column widths - adjusted to fit without scrolling
        self.table.setColumnWidth(0, 280)
        self.table.setColumnWidth(1, 120)
        self.table.setColumnWidth(2, 180)
        self.table.setColumnWidth(3, 130)
        self.table.setColumnWidth(4, 100)

        self.table.setStyleSheet("""
            QTableWidget {
                background-color: white; 
                border: none;
                gridline-color: #E8D4B8;
                border-radius: 15px;
                border-bottom-left-radius: 15px;
                border-bottom-right-radius: 15px;
            }
            QHeaderView::section {
                background-color: #6B3410; 
                color: white; 
                padding: 15px;
                border: none; 
                font-weight: bold;
                font-size: 15px;
            }
            QHeaderView::section:first {
                border-top-left-radius: 15px;
            }
            QHeaderView::section:last {
                border-top-right-radius: 15px;
            }
            QTableWidget::item { 
                padding: 12px; 
                color: #6B3410;
                border: none;
            }
        """)

        self.table.verticalHeader().setDefaultSectionSize(70)
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setStretchLastSection(False)

        self.populate_table()
        container_layout.addWidget(self.table)

        layout.addWidget(table_container)

        self.total_label = QLabel()
        self.total_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.total_label.setStyleSheet("""
            QLabel { 
                color: #6B3410; 
                font-size: 26px; 
                font-weight: bold; 
                padding: 15px 20px;
                margin-top: 10px;
            }
        """)
        self.update_total()
        layout.addWidget(self.total_label)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedSize(200, 50)
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #D4B896; color: #6B3410; border: none;
                border-radius: 25px; font-size: 16px; font-weight: bold;
            }
            QPushButton:hover { background-color: #C4A886; }
        """)
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(cancel_btn)

        confirm_btn = QPushButton("Confirm Order")
        confirm_btn.setFixedSize(200, 50)
        confirm_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        confirm_btn.setStyleSheet("""
            QPushButton {
                background-color: #6B3410; color: white; border: none;
                border-radius: 25px; font-size: 16px; font-weight: bold;
            }
            QPushButton:hover { background-color: #8B4513; }
        """)
        confirm_btn.clicked.connect(self.on_confirm)
        btn_layout.addWidget(confirm_btn)

        layout.addLayout(btn_layout)

    def populate_table(self):
        self.table.setRowCount(len(self.cart_items))

        # Adjust dialog height based on number of items
        row_height = 70
        header_height = 50
        other_elements_height = 250  # Title, total label, buttons, margins

        # Calculate new height
        table_height = len(self.cart_items) * row_height + header_height
        new_dialog_height = table_height + other_elements_height

        # Ensure dialog doesn't get too small or too large
        new_dialog_height = max(500, min(800, new_dialog_height))
        self.setFixedHeight(new_dialog_height)

        for row, item in enumerate(self.cart_items):
            # Item name - left aligned with padding
            name_item = QTableWidgetItem(item['name'])
            name_item.setFlags(name_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            name_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            self.table.setItem(row, 0, name_item)

            # Price - centered
            price_item = QTableWidgetItem(f"₱{item['price']:.2f}")
            price_item.setFlags(price_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            price_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, 1, price_item)

            # Quantity controls with +/- buttons
            qty_widget = QWidget()
            qty_layout = QHBoxLayout(qty_widget)
            qty_layout.setContentsMargins(10, 5, 10, 5)
            qty_layout.setSpacing(8)
            qty_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

            minus_btn = QPushButton("−")
            minus_btn.setFixedSize(35, 35)
            minus_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            minus_btn.setStyleSheet("""
                QPushButton {
                    background-color: #D4B896; 
                    color: #6B3410; 
                    border: none;
                    border-radius: 17px; 
                    font-size: 20px; 
                    font-weight: bold;
                }
                QPushButton:hover { 
                    background-color: #C4A886; 
                }
                QPushButton:pressed {
                    background-color: #B49876;
                }
            """)
            minus_btn.clicked.connect(lambda checked, r=row: self.decrease_quantity(r))
            qty_layout.addWidget(minus_btn)

            qty_label = QLabel(str(item['quantity']))
            qty_label.setFixedWidth(50)
            qty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            qty_label.setStyleSheet("""
                QLabel { 
                    color: #6B3410; 
                    font-size: 18px; 
                    font-weight: bold;
                    background-color: #F5F5F5;
                    border-radius: 5px;
                    padding: 5px;
                }
            """)
            qty_layout.addWidget(qty_label)

            plus_btn = QPushButton("+")
            plus_btn.setFixedSize(35, 35)
            plus_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            plus_btn.setStyleSheet("""
                QPushButton {
                    background-color: #6B3410; 
                    color: white; 
                    border: none;
                    border-radius: 17px; 
                    font-size: 20px; 
                    font-weight: bold;
                }
                QPushButton:hover { 
                    background-color: #8B4513; 
                }
                QPushButton:pressed {
                    background-color: #5A2A0A;
                }
            """)
            plus_btn.clicked.connect(lambda checked, r=row: self.increase_quantity(r))
            qty_layout.addWidget(plus_btn)

            self.table.setCellWidget(row, 2, qty_widget)

            # Subtotal - centered
            subtotal = item['price'] * item['quantity']
            subtotal_item = QTableWidgetItem(f"₱{subtotal:.2f}")
            subtotal_item.setFlags(subtotal_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            subtotal_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, 3, subtotal_item)

            # Delete button - centered in cell
            delete_widget = QWidget()
            delete_layout = QHBoxLayout(delete_widget)
            delete_layout.setContentsMargins(0, 0, 0, 0)
            delete_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

            remove_btn = QPushButton("🗑")
            remove_btn.setFixedSize(40, 40)
            remove_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            remove_btn.setStyleSheet("""
                QPushButton {
                    background-color: #D32F2F; 
                    color: white; 
                    border: none;
                    border-radius: 20px; 
                    font-size: 20px;
                }
                QPushButton:hover { 
                    background-color: #B71C1C; 
                }
                QPushButton:pressed {
                    background-color: #8B0000;
                }
            """)
            remove_btn.clicked.connect(lambda checked, r=row: self.remove_item(r))
            delete_layout.addWidget(remove_btn)

            self.table.setCellWidget(row, 4, delete_widget)

        # Fixed column widths - no auto-resize
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Fixed)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)
        self.table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeMode.Fixed)

    def increase_quantity(self, row):
        if row < len(self.cart_items):
            if self.cart_items[row]['quantity'] < 99:
                self.cart_items[row]['quantity'] += 1
                self.update_table_row(row)
                self.update_total()
                if self.parent_view:
                    self.parent_view.sync_cart(self.cart_items)

    def decrease_quantity(self, row):
        if row < len(self.cart_items):
            if self.cart_items[row]['quantity'] > 1:
                self.cart_items[row]['quantity'] -= 1
                self.update_table_row(row)
                self.update_total()
                if self.parent_view:
                    self.parent_view.sync_cart(self.cart_items)

    def update_table_row(self, row):
        """Update a specific row's quantity and subtotal"""
        qty_widget = self.table.cellWidget(row, 2)
        if qty_widget:
            qty_label = qty_widget.findChild(QLabel)
            if qty_label:
                qty_label.setText(str(self.cart_items[row]['quantity']))

        subtotal = self.cart_items[row]['price'] * self.cart_items[row]['quantity']
        self.table.item(row, 3).setText(f"₱{subtotal:.2f}")

    def remove_item(self, row):
        if row < len(self.cart_items):
            del self.cart_items[row]
            self.populate_table()
            self.update_total()
            if self.parent_view:
                self.parent_view.sync_cart(self.cart_items)

            if len(self.cart_items) == 0:
                QMessageBox.information(self, "Empty Cart", "Your cart is now empty.")
                self.reject()

    def update_total(self):
        total = sum(item['price'] * item['quantity'] for item in self.cart_items)
        item_count = sum(item['quantity'] for item in self.cart_items)
        self.total_label.setText(f"Total ({item_count} items): ₱{total:.2f}")

    def on_confirm(self):
        if not self.cart_items:
            QMessageBox.warning(self, "Empty Cart", "Your cart is empty!")
            return
        self.order_confirmed.emit(self.cart_items)
        self.accept()


class OrderReceiptDialog(QDialog):
    """Dialog showing order receipt after checkout"""

    def __init__(self, cart_items, order_number, parent=None):
        super().__init__(parent)
        self.cart_items = cart_items
        self.order_number = order_number
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Order Receipt")
        self.setFixedSize(450, 650)
        self.setStyleSheet("background-color: #F9F3E8;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Checkmark icon
        icon_label = QLabel("✓")
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_label.setStyleSheet("QLabel { color: #4CAF50; font-size: 72px; font-weight: bold; }")
        layout.addWidget(icon_label)

        # Title
        title = QLabel("Order Confirmed!")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("QLabel { color: #6B3410; font-size: 28px; font-weight: bold; }")
        layout.addWidget(title)

        # Order number
        order_label = QLabel(f"Order #{self.order_number}")
        order_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        order_label.setStyleSheet("QLabel { color: #8B4513; font-size: 18px; margin-bottom: 10px; }")
        layout.addWidget(order_label)

        # Receipt box
        receipt_frame = QFrame()
        receipt_frame.setStyleSheet("""
            QFrame {
                background-color: white; 
                border: 2px solid #D4B896;
                border-radius: 10px;
            }
        """)
        receipt_layout = QVBoxLayout(receipt_frame)
        receipt_layout.setSpacing(5)
        receipt_layout.setContentsMargins(25, 20, 25, 20)

        # Add all items as plain text
        for item in self.cart_items:
            subtotal = item['price'] * item['quantity']
            item_line = f"{item['quantity']}x {item['name']}"
            price_line = f"₱{subtotal:.2f}"

            # Create single line label for each item
            line_label = QLabel()
            line_label.setStyleSheet("color: #6B3410; font-size: 15px; padding: 3px 0px;")
            line_label.setText(
                f"<table width='100%' style='border:none;'><tr><td style='text-align:left;'>{item_line}</td><td style='text-align:right; font-weight:bold;'>{price_line}</td></tr></table>")
            receipt_layout.addWidget(line_label)

        # Add spacing before divider
        receipt_layout.addSpacing(10)

        # Divider line
        divider = QLabel()
        divider.setFixedHeight(2)
        divider.setStyleSheet("background-color: #8B4513;")
        receipt_layout.addWidget(divider)

        # Add spacing after divider
        receipt_layout.addSpacing(10)

        # Total line
        total = sum(item['price'] * item['quantity'] for item in self.cart_items)
        item_count = sum(item['quantity'] for item in self.cart_items)

        total_label = QLabel()
        total_label.setStyleSheet("color: #6B3410; font-size: 18px; padding: 5px 0px;")
        total_label.setText(
            f"<table width='100%' style='border:none;'><tr><td style='text-align:left; font-weight:bold;'>Total ({item_count} items)</td><td style='text-align:right; font-weight:bold; font-size:20px;'>₱{total:.2f}</td></tr></table>")
        receipt_layout.addWidget(total_label)

        layout.addWidget(receipt_frame)

        # Thank you message
        thank_you = QLabel("Thank you for your order!\nPresent this stub to the cashier.")
        thank_you.setAlignment(Qt.AlignmentFlag.AlignCenter)
        thank_you.setWordWrap(True)
        thank_you.setStyleSheet("QLabel { color: #8B4513; font-size: 14px; padding: 15px 10px; }")
        layout.addWidget(thank_you)

        # Close button
        close_btn = QPushButton("Close")
        close_btn.setFixedSize(200, 50)
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #6B3410; 
                color: white; 
                border: none;
                border-radius: 25px; 
                font-size: 16px; 
                font-weight: bold;
            }
            QPushButton:hover { background-color: #8B4513; }
            QPushButton:pressed { background-color: #5A2A0A; }
        """)
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn, alignment=Qt.AlignmentFlag.AlignCenter)


# ========== MenuView CLASS ==========
class MenuView(QMainWindow):
    category_changed = pyqtSignal(int)

    def __init__(self):
        super().__init__()
        self.cart_items = []
        self.category_buttons = {}
        try:
            self.menu_model = MenuModel()
        except NameError:
            # If MenuModel not imported, create stub
            class MenuModelStub:
                def save_order_to_db(self, cart_items, total_amount):
                    import datetime
                    return f"STUB{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}"

            self.menu_model = MenuModelStub()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Deal or Noodle - Menu")
        self.setGeometry(100, 100, 1400, 800)
        self.setStyleSheet("background-color: #F9F3E8;")

        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        header = self.create_header()
        main_layout.addWidget(header)

        category_layout = self.create_category_buttons()
        main_layout.addLayout(category_layout)

        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setStyleSheet("background-color: #8B4513; min-height: 3px;")
        main_layout.addWidget(divider)

        # Create scroll area for menu items
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll_area.setStyleSheet("""
            QScrollArea { 
                border: none; 
                background-color: transparent; 
            }
            QScrollBar:horizontal {
                border: none; 
                background: #E8D4B8; 
                height: 12px;
                margin: 0px; 
                border-radius: 6px;
            }
            QScrollBar::handle:horizontal {
                background: #6B3410; 
                min-width: 50px; 
                border-radius: 6px;
            }
            QScrollBar::handle:horizontal:hover { 
                background: #8B4513; 
            }
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
                border: none; 
                background: none;
            }
        """)

        # Create the container for menu items
        self.menu_container = QWidget()
        self.menu_layout = QHBoxLayout(self.menu_container)
        self.menu_layout.setSpacing(20)
        self.menu_layout.setContentsMargins(20, 10, 20, 10)
        self.menu_layout.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)

        self.scroll_area.setWidget(self.menu_container)
        self.scroll_area.setMinimumHeight(400)

        main_layout.addWidget(self.scroll_area, 1)

        footer = self.create_footer()
        main_layout.addWidget(footer)

    def create_header(self):
        header = QWidget()
        header.setFixedHeight(120)
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.addStretch()

        logo = QLabel()
        logo.setFixedSize(100, 100)
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo.setStyleSheet("QLabel { background-color: transparent; border: none; }")

        assets_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets', 'dsa.png')

        if os.path.exists(assets_path):
            logo_pixmap = QPixmap(assets_path)
            if not logo_pixmap.isNull():
                logo.setPixmap(logo_pixmap.scaled(100, 100, Qt.AspectRatioMode.KeepAspectRatio,
                                                  Qt.TransformationMode.SmoothTransformation))
            else:
                logo.setText(" ")
                logo.setStyleSheet("QLabel { background-color: transparent; color: #6B3410; font-size: 48px; }")
        else:
            logo.setText("")
            logo.setStyleSheet("QLabel { background-color: transparent; color: #6B3410; font-size: 48px; }")

        header_layout.addWidget(logo)
        header_layout.addStretch()
        return header

    def create_category_buttons(self):
        layout = QHBoxLayout()
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        categories = [
            ("Noodles", 1), ("Rice Meals", 2), ("Appetizers", 3),
            ("Drinks", 4), ("Desserts", 5)
        ]

        for name, cat_id in categories:
            btn = QPushButton(name)
            btn.setFixedSize(180, 50)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet(self.get_category_button_style(False))
            btn.clicked.connect(lambda checked, cid=cat_id: self.on_category_clicked(cid))
            self.category_buttons[cat_id] = btn
            layout.addWidget(btn)

        return layout

    def get_category_button_style(self, active=False):
        if active:
            return """
                QPushButton {
                    background-color: #8B4513; color: white; border: none;
                    border-radius: 25px; font-size: 16px; font-weight: bold;
                }
                QPushButton:hover { background-color: #A0522D; }
            """
        else:
            return """
                QPushButton {
                    background-color: #6B3410; color: white; border: none;
                    border-radius: 25px; font-size: 16px; font-weight: bold;
                }
                QPushButton:hover { background-color: #8B4513; }
            """

    def on_category_clicked(self, category_id):
        for cat_id, btn in self.category_buttons.items():
            btn.setStyleSheet(self.get_category_button_style(cat_id == category_id))
        self.category_changed.emit(category_id)

    def create_footer(self):
        footer = QWidget()
        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(0, 0, 0, 0)

        self.total_label = QLabel("Total: ₱0.00")
        self.total_label.setStyleSheet("QLabel { color: #6B3410; font-size: 24px; font-weight: bold; }")
        footer_layout.addWidget(self.total_label)
        footer_layout.addStretch()

        self.checkout_btn = QPushButton("Proceed To Checkout")
        self.checkout_btn.setFixedSize(400, 50)
        self.checkout_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.checkout_btn.setStyleSheet("""
            QPushButton {
                background-color: #6B3410; color: white; border: none;
                border-radius: 25px; font-size: 18px; font-weight: bold;
            }
            QPushButton:hover { background-color: #8B4513; }
        """)
        # Show checkout dialog
        self.checkout_btn.clicked.connect(self.on_checkout_clicked)
        footer_layout.addWidget(self.checkout_btn)

        self.cart_badge = QLabel("0")
        self.cart_badge.setFixedSize(35, 35)
        self.cart_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.cart_badge.setStyleSheet("""
            QLabel {
                background-color: white; color: #6B3410; border-radius: 17px;
                font-size: 16px; font-weight: bold;
            }
        """)
        footer_layout.addWidget(self.cart_badge)
        return footer

    def populate_categories(self, categories):
        self.categories = categories
        if categories:
            self.on_category_clicked(categories[0]['id'])

    def populate_menu_items(self, items):
        # Clear existing items
        while self.menu_layout.count():
            child = self.menu_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        # Add new menu cards
        for item in items:
            card = self.create_menu_card(item)
            self.menu_layout.addWidget(card)

        # Calculate required width for horizontal scrolling
        card_width = 220  # Width of each card
        spacing = 20  # Spacing between cards
        required_width = len(items) * (card_width + spacing) + 40  # 40 for margins

        # Set minimum width to ensure horizontal scrollbar appears when needed
        self.menu_container.setMinimumWidth(required_width)
        self.menu_container.adjustSize()

        # Add stretch only if there are fewer items than can fit
        if len(items) <= 5:  # Adjust this number based on your window width
            self.menu_layout.addStretch()

    def create_menu_card(self, item):
        card = QFrame()
        card.setFixedSize(220, 320)
        card.setStyleSheet("""
            QFrame { background-color: #E8D4B8; border-radius: 15px; }
            QFrame:hover { background-color: #D4B896; }
        """)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        img_label = QLabel()
        img_label.setFixedSize(200, 200)
        img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        category_styles = {
            1: {"icon": "🍜", "color": "#8B4513"},
            2: {"icon": "🍚", "color": "#CD853F"},
            3: {"icon": "🍤", "color": "#F4A460"},
            4: {"icon": "🥤", "color": "#48D1CC"},
            5: {"icon": "🍰", "color": "#FFB6C1"}
        }

        cat_id = item.get('category_id', 1)
        style = category_styles.get(cat_id, category_styles[1])

        img_label.setStyleSheet(
            f"QLabel {{ background-color: {style['color']}; border-radius: 10px; color: white; font-size: 64px; }}")

        if item.get('image_path'):
            pixmap = QPixmap(item['image_path'])
            if not pixmap.isNull():
                img_label.setPixmap(pixmap.scaled(200, 200, Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                                                  Qt.TransformationMode.SmoothTransformation))
            else:
                img_label.setText(style['icon'])
        else:
            img_label.setText(style['icon'])

        layout.addWidget(img_label)

        name_label = QLabel(item['name'])
        name_label.setWordWrap(True)
        name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        name_label.setStyleSheet("QLabel { color: #6B3410; font-size: 14px; font-weight: bold; }")
        layout.addWidget(name_label)

        price_label = QLabel(f"₱{item['price']:.2f}")
        price_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        price_label.setStyleSheet("QLabel { color: #8B4513; font-size: 16px; font-weight: bold; }")
        layout.addWidget(price_label)

        card.mousePressEvent = lambda event: self.show_item_preview(item)
        card.setCursor(Qt.CursorShape.PointingHandCursor)

        return card

    def show_item_preview(self, item):
        dialog = ItemPreviewDialog(item, self)
        dialog.item_confirmed.connect(self.add_to_cart)
        dialog.exec()

    def add_to_cart(self, item, quantity):
        for cart_item in self.cart_items:
            if cart_item['id'] == item['id']:
                cart_item['quantity'] += quantity
                self.update_cart_display()
                return

        cart_item = item.copy()
        cart_item['quantity'] = quantity
        self.cart_items.append(cart_item)
        self.update_cart_display()

    def update_cart_display(self):
        total = sum(item['price'] * item['quantity'] for item in self.cart_items)
        item_count = sum(item['quantity'] for item in self.cart_items)
        self.cart_badge.setText(str(item_count))
        self.total_label.setText(f"Total: ₱{total:.2f}")

    def on_checkout_clicked(self):
        """Show checkout confirmation dialog with table"""
        if not self.cart_items:
            QMessageBox.information(self, "Empty Cart", "Please add items to your cart before checking out.")
            return

        # Show checkout dialog with table
        dialog = CheckoutDialog(self.cart_items, self)
        dialog.order_confirmed.connect(self.process_order_from_dialog)
        dialog.exec()

    def sync_cart(self, updated_cart):
        """Sync cart with updates from checkout dialog"""
        self.cart_items.clear()
        for item in updated_cart:
            self.cart_items.append(item.copy())
        self.update_cart_display()

    def process_order_from_dialog(self, final_cart_items):
        """Process order from checkout dialog"""
        # Calculate total amount
        total_amount = sum(item['price'] * item['quantity'] for item in final_cart_items)

        # Save order to database
        order_number = self.menu_model.save_order_to_db(final_cart_items, total_amount)

        if order_number:
            # Show receipt
            receipt = OrderReceiptDialog(final_cart_items, order_number, self)
            receipt.exec()
            self.cart_items = []
            self.update_cart_display()
        else:
            QMessageBox.warning(self, "Error", "Failed to save order to database. Please try again.")

    def process_order(self, final_cart_items):
        """Legacy method - keep for compatibility"""
        self.process_order_from_dialog(final_cart_items)

    def get_cart_items(self):
        return self.cart_items

    def clear_cart(self):
        self.cart_items = []
        self.update_cart_display()