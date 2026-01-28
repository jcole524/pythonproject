from datetime import datetime, timedelta
import os
import platform
import subprocess

from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton, QTabWidget, QTableWidget,
                             QTableWidgetItem, QHeaderView, QMessageBox, QFrame,
                             QComboBox, QScrollArea, QGridLayout, QSizePolicy,
                             QFileDialog, QDateEdit)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor
import pyqtgraph as pg
import numpy as np


class AdminDashboard(QMainWindow):
    logout_clicked = pyqtSignal()
    refresh_requested = pyqtSignal()
    toggle_availability = pyqtSignal(int, bool)  # menu_item_id, new_status
    date_range_changed = pyqtSignal(str, datetime, datetime)  # period, start_date, end_date

    def __init__(self, admin_data):
        super().__init__()
        self.admin_data = admin_data
        self.current_stats = {}  # Initialize to store stats for PDF export
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle(f"Admin Dashboard - {self.admin_data.get('full_name', 'Admin')}")
        self.setGeometry(100, 100, 1400, 900)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #F9F3E8;
            }
        """)

        # Main widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)

        # Header
        header = self.create_header()
        main_layout.addWidget(header)

        # Dashboard filter
        filter_container = self.create_dashboard_filter()
        main_layout.addWidget(filter_container)

        # Tab Widget
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 2px solid #D4B896;
                border-radius: 10px;
                background-color: white;
            }
            QTabBar::tab {
                background-color: #E8D4B8;
                color: #6B3410;
                padding: 12px 30px;
                margin-right: 5px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-size: 14px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background-color: white;
                color: #6B3410;
            }
            QTabBar::tab:hover {
                background-color: #D4B896;
            }
        """)

        # Create tabs
        self.dashboard_tab = self.create_dashboard_tab()
        self.menu_tab = self.create_menu_management_tab()
        self.orders_tab = self.create_orders_tab()

        self.tabs.addTab(self.dashboard_tab, "📊 Dashboard")
        self.tabs.addTab(self.menu_tab, "🍜 Menu Management")
        self.tabs.addTab(self.orders_tab, "📦 Recent Orders")

        main_layout.addWidget(self.tabs)

    def create_header(self):
        header = QWidget()
        header.setFixedHeight(80)
        header.setStyleSheet("""
            QWidget {
                background-color: white;
                border-radius: 15px;
            }
        """)
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(20, 10, 20, 10)

        # Welcome text
        welcome = QLabel(f"Welcome, {self.admin_data.get('full_name', 'Admin')}!")
        welcome.setStyleSheet("""
            QLabel {
                color: #6B3410;
                font-size: 22px;
                font-weight: bold;
                background-color: transparent;
                border: none;
            }
        """)

        # Spacer
        header_layout.addWidget(welcome)
        header_layout.addStretch()

        # Buttons
        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.setFixedSize(120, 40)
        refresh_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        refresh_btn.clicked.connect(self.refresh_requested.emit)

        logout_btn = QPushButton("🚪 Logout")
        logout_btn.setFixedSize(120, 40)
        logout_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_btn.clicked.connect(self.logout_clicked.emit)

        # Apply consistent styling
        button_style = """
            QPushButton {
                background-color: #6B3410;
                color: white;
                border: 2px solid #8B4513;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #8B4513;
                border-color: #6B3410;
            }
            QPushButton:pressed {
                background-color: #5A2A0A;
            }
        """

        refresh_btn.setStyleSheet(button_style)
        logout_btn.setStyleSheet(button_style)

        # Add spacing between buttons
        header_layout.addWidget(refresh_btn)
        header_layout.addSpacing(10)
        header_layout.addWidget(logout_btn)

        return header

    def create_dashboard_filter(self):
        """Create dashboard filter for time period"""
        filter_container = QWidget()
        filter_container.setFixedHeight(80)  # Increased height for date range
        filter_container.setStyleSheet("""
            QWidget {
                background-color: white;
                border-radius: 10px;
            }
        """)
        filter_layout = QHBoxLayout(filter_container)
        filter_layout.setContentsMargins(20, 10, 20, 10)

        filter_label = QLabel("Dashboard Time Period:")
        filter_label.setStyleSheet("color: #6B3410; font-weight: bold; font-size: 14px;")

        # Combo box with custom range option
        self.dashboard_period_combo = QComboBox()
        self.dashboard_period_combo.addItems([
            "Daily",
            "Weekly",
            "Monthly",
            "Yearly",
            "All Time",
            "Custom Range"
        ])
        self.dashboard_period_combo.setFixedWidth(150)
        self.dashboard_period_combo.setStyleSheet("""
            QComboBox {
                background-color: white;
                border: 2px solid #D4B896;
                border-radius: 8px;
                padding: 8px;
                color: #6B3410;
                font-size: 14px;
            }
            QComboBox:hover {
                border-color: #8B4513;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #6B3410;
                margin-right: 10px;
            }
        """)
        self.dashboard_period_combo.currentTextChanged.connect(self.on_period_changed)

        # Date range widgets (hidden by default)
        date_range_container = QWidget()
        date_range_layout = QHBoxLayout(date_range_container)
        date_range_layout.setContentsMargins(0, 0, 0, 0)
        date_range_layout.setSpacing(10)

        # From date
        from_label = QLabel("From:")
        from_label.setStyleSheet("color: #6B3410; font-weight: bold; font-size: 14px;")

        self.from_date_edit = QDateEdit()
        self.from_date_edit.setCalendarPopup(True)
        self.from_date_edit.setDate(datetime.now().date() - timedelta(days=30))
        self.from_date_edit.setFixedWidth(120)
        self.from_date_edit.setStyleSheet("""
            QDateEdit {
                background-color: white;
                border: 2px solid #D4B896;
                border-radius: 8px;
                padding: 6px;
                color: #6B3410;
                font-size: 13px;
            }
            QDateEdit:hover {
                border-color: #8B4513;
            }
            QDateEdit::drop-down {
                border: none;
                width: 20px;
            }
        """)
        self.from_date_edit.setDisplayFormat("yyyy-MM-dd")
        self.from_date_edit.dateChanged.connect(self.on_date_range_changed)

        # To date
        to_label = QLabel("To:")
        to_label.setStyleSheet("color: #6B3410; font-weight: bold; font-size: 14px;")

        self.to_date_edit = QDateEdit()
        self.to_date_edit.setCalendarPopup(True)
        self.to_date_edit.setDate(datetime.now().date())
        self.to_date_edit.setFixedWidth(120)
        self.to_date_edit.setStyleSheet("""
            QDateEdit {
                background-color: white;
                border: 2px solid #D4B896;
                border-radius: 8px;
                padding: 6px;
                color: #6B3410;
                font-size: 13px;
            }
            QDateEdit:hover {
                border-color: #8B4513;
            }
            QDateEdit::drop-down {
                border: none;
                width: 20px;
            }
        """)
        self.to_date_edit.setDisplayFormat("yyyy-MM-dd")
        self.to_date_edit.dateChanged.connect(self.on_date_range_changed)

        # Apply button for custom range
        self.apply_range_btn = QPushButton("Apply")
        self.apply_range_btn.setFixedSize(80, 30)
        self.apply_range_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.apply_range_btn.setStyleSheet("""
            QPushButton {
                background-color: #6B3410;
                color: white;
                border: 2px solid #8B4513;
                border-radius: 6px;
                font-size: 13px;
                font-weight: bold;
                padding: 5px;
            }
            QPushButton:hover {
                background-color: #8B4513;
                border-color: #6B3410;
            }
            QPushButton:pressed {
                background-color: #5A2A0A;
            }
        """)
        self.apply_range_btn.clicked.connect(self.on_apply_custom_range)

        date_range_layout.addWidget(from_label)
        date_range_layout.addWidget(self.from_date_edit)
        date_range_layout.addWidget(to_label)
        date_range_layout.addWidget(self.to_date_edit)
        date_range_layout.addWidget(self.apply_range_btn)

        # Initially hide date range widgets
        date_range_container.setVisible(False)
        self.date_range_container = date_range_container

        filter_layout.addWidget(filter_label)
        filter_layout.addWidget(self.dashboard_period_combo)
        filter_layout.addWidget(date_range_container)
        filter_layout.addStretch()

        # PDF Export Button
        pdf_btn = QPushButton("📄 Export Report to PDF")
        pdf_btn.setFixedSize(200, 40)
        pdf_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        pdf_btn.setStyleSheet("""
            QPushButton {
                background-color: #8B4513;
                color: white;
                border: 2px solid #6B3410;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #A0522D;
                border-color: #8B4513;
            }
            QPushButton:pressed {
                background-color: #6B3410;
            }
        """)
        pdf_btn.clicked.connect(self.export_to_pdf)

        filter_layout.addStretch()
        filter_layout.addWidget(pdf_btn)

        return filter_container

    def on_period_changed(self, period_text):
        """Handle period selection change"""
        if period_text == "Custom Range":
            # Show date range widgets
            self.date_range_container.setVisible(True)
            self.apply_range_btn.setEnabled(True)
        else:
            # Hide date range widgets and trigger refresh
            self.date_range_container.setVisible(False)
            self.refresh_requested.emit()

    def on_date_range_changed(self):
        """Handle date changes in custom range"""
        # Validate date range
        from_date = self.from_date_edit.date().toPyDate()
        to_date = self.to_date_edit.date().toPyDate()

        if from_date > to_date:
            self.apply_range_btn.setEnabled(False)
            self.apply_range_btn.setStyleSheet("""
                QPushButton {
                    background-color: #CCCCCC;
                    color: #666666;
                    border: 2px solid #AAAAAA;
                    border-radius: 6px;
                    font-size: 13px;
                    font-weight: bold;
                    padding: 5px;
                }
            """)
        else:
            self.apply_range_btn.setEnabled(True)
            self.apply_range_btn.setStyleSheet("""
                QPushButton {
                    background-color: #6B3410;
                    color: white;
                    border: 2px solid #8B4513;
                    border-radius: 6px;
                    font-size: 13px;
                    font-weight: bold;
                    padding: 5px;
                }
                QPushButton:hover {
                    background-color: #8B4513;
                    border-color: #6B3410;
                }
                QPushButton:pressed {
                    background-color: #5A2A0A;
                }
            """)

    def on_apply_custom_range(self):
        """Apply custom date range and refresh data"""
        from_date = self.from_date_edit.date().toPyDate()
        to_date = self.to_date_edit.date().toPyDate()

        if from_date > to_date:
            QMessageBox.warning(
                self,
                "Invalid Date Range",
                "The 'From' date cannot be after the 'To' date."
            )
            return

        # Convert dates to datetime with time component
        start_datetime = datetime.combine(from_date, datetime.min.time())
        end_datetime = datetime.combine(to_date, datetime.max.time())

        # Emit signal with custom range
        self.date_range_changed.emit("custom_range", start_datetime, end_datetime)
        self.refresh_requested.emit()

    def get_selected_date_range(self):
        """Get selected date range based on period selection"""
        period = self.dashboard_period_combo.currentText()
        now = datetime.now()

        if period == "Daily":
            # Today
            start_date = datetime(now.year, now.month, now.day, 0, 0, 0)
            end_date = datetime(now.year, now.month, now.day, 23, 59, 59)
            return start_date, end_date

        elif period == "Weekly":
            # This week (Monday to Sunday)
            start_date = now - timedelta(days=now.weekday())
            start_date = datetime(start_date.year, start_date.month, start_date.day, 0, 0, 0)
            end_date = start_date + timedelta(days=6, hours=23, minutes=59, seconds=59)
            return start_date, end_date

        elif period == "Monthly":
            # This month
            start_date = datetime(now.year, now.month, 1, 0, 0, 0)
            if now.month == 12:
                end_date = datetime(now.year + 1, 1, 1, 23, 59, 59) - timedelta(days=1)
            else:
                end_date = datetime(now.year, now.month + 1, 1, 23, 59, 59) - timedelta(days=1)
            return start_date, end_date

        elif period == "Yearly":
            # This year
            start_date = datetime(now.year, 1, 1, 0, 0, 0)
            end_date = datetime(now.year, 12, 31, 23, 59, 59)
            return start_date, end_date

        elif period == "All Time":
            # No date filter
            return None, None

        elif period == "Custom Range":
            # Get dates from date editors
            from_date = self.from_date_edit.date().toPyDate()
            to_date = self.to_date_edit.date().toPyDate()


            start_datetime = datetime.combine(from_date, datetime.min.time())
            end_datetime = datetime.combine(to_date, datetime.max.time())

            return start_datetime, end_datetime

        return None, None

    def create_dashboard_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        # Stats cards (Total Revenue, Best Seller)
        stats_container = self.create_stats_cards()
        layout.addWidget(stats_container)

        # Create a grid layout for the graphs
        grid_layout = QGridLayout()
        grid_layout.setSpacing(20)

        # Graph 1: Total Revenue
        self.revenue_graph_widget = self.create_graph_widget("Total Revenue", "#8B4513")
        grid_layout.addWidget(self.revenue_graph_widget, 0, 0)

        # Graph 2: Best Sellers
        self.best_sellers_graph_widget = self.create_graph_widget("                  Deal Or Noodle", "#A0522D")
        grid_layout.addWidget(self.best_sellers_graph_widget, 0, 1)

        layout.addLayout(grid_layout)
        layout.addStretch()

        return tab

    def create_stats_cards(self):
        """Create stat cards for dashboard"""
        container = QWidget()
        container.setFixedHeight(120)
        layout = QHBoxLayout(container)
        layout.setSpacing(20)
        layout.setContentsMargins(0, 0, 0, 0)

        # Create 2 stat cards
        self.total_revenue_card = self.create_stat_card("Total Revenue", "₱0.00", "#8B4513")
        self.top_item_card = self.create_stat_card("Best Seller", "N/A", "#A0522D")

        # Add some stretch to center the cards
        layout.addStretch()
        layout.addWidget(self.total_revenue_card)
        layout.addWidget(self.top_item_card)
        layout.addStretch()

        return container

    def create_stat_card(self, title, value, color):
        """Create a single stat card"""
        card = QFrame()
        card.setFixedSize(350, 100)
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border: 2px solid {color};
                border-radius: 10px;
            }}
        """)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(15, 10, 15, 10)
        layout.setSpacing(5)

        # Title
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-size: 16px;
                font-weight: bold;
            }}
        """)
        layout.addWidget(title_label)

        # Value
        value_label = QLabel(value)
        value_label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-size: 28px;
                font-weight: bold;
            }}
        """)
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        value_label.setWordWrap(True)
        layout.addWidget(value_label)

        layout.addStretch()
        return card

    def update_stats_cards(self, total_orders, total_revenue, top_item, top_count, avg_order):
        """Update the stat cards with new values"""
        try:
            # Update total revenue
            total_revenue_label = self.total_revenue_card.findChild(QLabel, None)
            if total_revenue_label:
                for i in range(self.total_revenue_card.layout().count()):
                    widget = self.total_revenue_card.layout().itemAt(i).widget()
                    if isinstance(widget, QLabel) and widget.text() != "Total Revenue":
                        widget.setText(f"₱{total_revenue:,.2f}")
                        break

            # Update top item (Best Seller)
            top_item_label = self.top_item_card.findChild(QLabel, None)
            if top_item_label:
                for i in range(self.top_item_card.layout().count()):
                    widget = self.top_item_card.layout().itemAt(i).widget()
                    if isinstance(widget, QLabel) and widget.text() != "Best Seller":
                        if top_item != "No Data":
                            item_name = top_item
                            if len(item_name) > 25:
                                item_name = item_name[:25] + "..."
                            widget.setText(f"{item_name}")
                            widget.setToolTip(f"{top_item}")
                        else:
                            widget.setText("N/A")
                            widget.setToolTip("")
                        break
        except Exception as e:
            print(f"Error updating stats cards: {e}")

    def create_graph_widget(self, title, color):
        """Create a graph widget with title"""
        widget = QWidget()
        widget.setStyleSheet(f"""
            QWidget {{
                background-color: white;
                border: 2px solid {color};
                border-radius: 10px;
            }}
        """)
        widget.setMinimumHeight(400)

        layout = QVBoxLayout(widget)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)

        # Title
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-size: 18px;
                font-weight: bold;
                padding-bottom: 5px;
            }}
        """)
        layout.addWidget(title_label)

        # Graph placeholder
        graph_placeholder = QLabel("Loading graph...")
        graph_placeholder.setStyleSheet(f"""
            QLabel {{
                color: #A88C6C;
                font-size: 14px;
                font-style: italic;
                background-color: #FFF8F0;
                border-radius: 5px;
                padding: 20px;
                min-height: 300px;
            }}
        """)
        graph_placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(graph_placeholder)

        # Store reference to placeholder for later replacement
        if title == "Total Revenue":
            self.revenue_graph_placeholder = graph_placeholder
        elif title == "Best Sellers":
            self.best_sellers_graph_placeholder = graph_placeholder

        return widget

    def create_menu_management_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Header
        header = QLabel("Menu Item Management")
        header.setStyleSheet("""
            QLabel {
                color: #6B3410;
                font-size: 20px;
                font-weight: bold;
                margin-bottom: 10px;
            }
        """)
        layout.addWidget(header)

        # Table Container
        table_container = QFrame()
        table_container.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 3px solid #8B4513;
                border-radius: 12px;
                padding: 5px;
            }
        """)
        table_layout = QVBoxLayout(table_container)
        table_layout.setContentsMargins(2, 2, 2, 2)

        # Table
        self.menu_table = QTableWidget()
        self.menu_table.setColumnCount(6)
        self.menu_table.setHorizontalHeaderLabels([
            "ID", "Name", "Category", "Price", "Status", "Action"
        ])

        header = self.menu_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)  # ID
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)  # Name
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Fixed)  # Category
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)  # Price
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Fixed)  # Status
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.Fixed)  # Action

        # Set column widths
        self.menu_table.setColumnWidth(0, 80)
        self.menu_table.setColumnWidth(2, 150)
        self.menu_table.setColumnWidth(3, 120)
        self.menu_table.setColumnWidth(4, 120)
        self.menu_table.setColumnWidth(5, 200)

        self.menu_table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: none;
                alternate-background-color: #FFF8F0;
                gridline-color: #D4B896;
                outline: none;
            }
            QHeaderView::section {
                background-color: #8B4513;
                color: white;
                padding: 12px 8px;
                border: none;
                font-weight: bold;
                font-size: 14px;
                border-right: 1px solid #A0522D;
                border-bottom: 2px solid #6B3410;
            }
            QHeaderView::section:last {
                border-right: none;
            }
            QTableWidget::item {
                padding: 10px 8px;
                color: #6B3410;
                border-right: 1px solid #E8D4B8;
                border-bottom: 1px solid #E8D4B8;
                font-size: 13px;
            }
            QTableWidget::item:selected {
                background-color: #F5E6D3;
                color: #6B3410;
            }
            QTableWidget QPushButton {
                background-color: #6B3410;
                color: white;
                border: 2px solid #8B4513;
                border-radius: 6px;
                padding: 6px 10px;
                font-weight: bold;
                font-size: 12px;
                margin: 2px;
                max-width: 180px;
            }
            QTableWidget QPushButton:hover {
                background-color: #8B4513;
                border-color: #6B3410;
            }
            QTableWidget QPushButton:pressed {
                background-color: #5A2A0A;
            }
        """)

        self.menu_table.setAlternatingRowColors(True)
        self.menu_table.setShowGrid(True)
        self.menu_table.setGridStyle(Qt.PenStyle.SolidLine)

        # Make table non-editable
        self.menu_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.menu_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.menu_table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)

        # Set row height
        self.menu_table.verticalHeader().setDefaultSectionSize(50)
        self.menu_table.verticalHeader().setVisible(False)

        # Add margin
        self.menu_table.setContentsMargins(5, 5, 5, 5)

        table_layout.addWidget(self.menu_table)
        layout.addWidget(table_container)

        return tab

    def create_orders_tab(self):
        """Create Recent Orders tab (no period filter)"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Header - No filter, just title
        header = QLabel("Recent Orders (All Orders for Selected Period)")
        header.setStyleSheet("""
            QLabel {
                color: #6B3410;
                font-size: 18px;
                font-weight: bold;
                margin-bottom: 10px;
            }
        """)
        layout.addWidget(header)

        # Orders table container
        orders_container = QFrame()
        orders_container.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 3px solid #8B4513;
                border-radius: 12px;
                padding: 5px;
            }
        """)
        orders_layout = QVBoxLayout(orders_container)
        orders_layout.setContentsMargins(2, 2, 2, 2)

        # Orders table - enable horizontal scrolling
        self.orders_table = QTableWidget()
        self.orders_table.setColumnCount(4)
        self.orders_table.setHorizontalHeaderLabels([
            "Order #", "Items", "Total", "Date & Time"
        ])

        # Configure header
        header = self.orders_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)  # Order #
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)  # Items - stretches to fill
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Fixed)  # Total
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)  # Date & Time

        # Set initial column widths
        self.orders_table.setColumnWidth(0, 100)  # Order #
        self.orders_table.setColumnWidth(2, 120)  # Total
        self.orders_table.setColumnWidth(3, 180)  # Date & Time

        self.orders_table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: none;
                alternate-background-color: #FFF8F0;
                gridline-color: #D4B896;
                outline: none;
            }
            QHeaderView::section {
                background-color: #8B4513;
                color: white;
                padding: 12px 8px;
                border: none;
                font-weight: bold;
                font-size: 14px;
                border-right: 1px solid #A0522D;
                border-bottom: 2px solid #6B3410;
            }
            QHeaderView::section:last {
                border-right: none;
            }
            QTableWidget::item {
                padding: 8px 5px;
                color: #6B3410;
                border-right: 1px solid #E8D4B8;
                border-bottom: 1px solid #E8D4B8;
                font-size: 12px;
            }
            QTableWidget::item:selected {
                background-color: #F5E6D3;
                color: #6B3410;
            }
        """)
        self.orders_table.setAlternatingRowColors(True)
        self.orders_table.setShowGrid(True)
        self.orders_table.setGridStyle(Qt.PenStyle.SolidLine)

        # Make table non-editable
        self.orders_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.orders_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.orders_table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)

        # Set row height
        self.orders_table.verticalHeader().setDefaultSectionSize(50)
        self.orders_table.verticalHeader().setVisible(False)

        orders_layout.addWidget(self.orders_table)
        layout.addWidget(orders_container)

        return tab

    def populate_menu_table(self, menu_items):
        """Populate menu management table"""
        self.menu_table.setRowCount(0)

        for item in menu_items:
            row = self.menu_table.rowCount()
            self.menu_table.insertRow(row)
            self.menu_table.setRowHeight(row, 55)

            # ID
            id_item = QTableWidgetItem(str(item['id']))
            id_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
            id_item.setFlags(id_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            id_item.setBackground(QColor(255, 248, 240))
            self.menu_table.setItem(row, 0, id_item)

            # Name
            name_item = QTableWidgetItem(item['name'])
            name_item.setFlags(name_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            name_item.setBackground(QColor(255, 248, 240))
            if len(item['name']) > 30:
                name_item.setToolTip(item['name'])
            self.menu_table.setItem(row, 1, name_item)

            # Category
            category_item = QTableWidgetItem(item['category'])
            category_item.setFlags(category_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            category_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
            category_item.setBackground(QColor(255, 248, 240))
            self.menu_table.setItem(row, 2, category_item)

            # Price
            price_item = QTableWidgetItem(f"₱{item['price']:.2f}")
            price_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
            price_item.setFlags(price_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            price_item.setBackground(QColor(255, 248, 240))
            self.menu_table.setItem(row, 3, price_item)

            # Status
            status = "Available" if item['is_available'] else "Sold Out"
            status_item = QTableWidgetItem(status)
            status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
            status_item.setFlags(status_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            if item['is_available']:
                status_item.setForeground(QColor(0, 128, 0))
                status_item.setBackground(QColor(240, 255, 240))
            else:
                status_item.setForeground(QColor(178, 34, 34))
                status_item.setBackground(QColor(255, 240, 240))
            self.menu_table.setItem(row, 4, status_item)

            # Toggle button
            toggle_btn = QPushButton()
            if item['is_available']:
                toggle_btn.setText("Mark as Sold Out")
            else:
                toggle_btn.setText("Mark as Available")

            toggle_btn.setStyleSheet("""
                QPushButton {
                    background-color: #6B3410;
                    color: white;
                    border: 2px solid #8B4513;
                    border-radius: 5px;
                    padding: 6px 8px;
                    font-weight: bold;
                    font-size: 11px;
                    margin: 1px;
                    min-width: 140px;
                    max-width: 180px;
                }
                QPushButton:hover {
                    background-color: #8B4513;
                    border-color: #6B3410;
                }
                QPushButton:pressed {
                    background-color: #5A2A0A;
                }
            """)

            toggle_btn.setCursor(Qt.CursorShape.PointingHandCursor)

            # Create container widget
            btn_container = QWidget()
            btn_layout = QHBoxLayout(btn_container)
            btn_layout.setContentsMargins(2, 2, 2, 2)
            btn_layout.addWidget(toggle_btn)
            btn_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

            toggle_btn.clicked.connect(lambda checked, item_id=item['id'], available=item['is_available']:
                                       self.toggle_availability.emit(item_id, not available))

            self.menu_table.setCellWidget(row, 5, btn_container)

        # Add empty space
        self.menu_table.setRowCount(self.menu_table.rowCount() + 1)
        self.menu_table.setRowHeight(self.menu_table.rowCount() - 1, 20)

    def populate_orders_table(self, orders):
        """Populate orders table with recent orders showing ALL items"""
        self.orders_table.setRowCount(0)

        if not orders:
            self.orders_table.setRowCount(1)
            self.orders_table.setSpan(0, 0, 1, 4)
            no_data = QTableWidgetItem("No orders found for selected period")
            no_data.setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
            no_data.setFlags(no_data.flags() & ~Qt.ItemFlag.ItemIsEditable)
            no_data.setForeground(QColor(139, 69, 19))
            no_data.setBackground(QColor(255, 248, 240))
            self.orders_table.setItem(0, 0, no_data)
            self.orders_table.setRowHeight(0, 60)
            return

        for order in orders:
            row = self.orders_table.rowCount()
            self.orders_table.insertRow(row)
            self.orders_table.setRowHeight(row, 50)

            order_num, items, total, date = order[:4]  # Only take first 4 elements

            # Order number
            num_item = QTableWidgetItem(order_num)
            num_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
            num_item.setFlags(num_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            num_item.setBackground(QColor(255, 248, 240))
            self.orders_table.setItem(row, 0, num_item)

            # Items - Show all items, will wrap and expand with stretch
            items_item = QTableWidgetItem(items)
            items_item.setFlags(items_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            items_item.setBackground(QColor(255, 248, 240))
            # Show full items as tooltip
            if len(items) > 100:
                items_item.setToolTip(items)
            items_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            self.orders_table.setItem(row, 1, items_item)

            # Total
            total_item = QTableWidgetItem(f"₱{total}")
            total_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
            total_item.setFlags(total_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            total_item.setBackground(QColor(255, 248, 240))
            self.orders_table.setItem(row, 2, total_item)

            # Date
            date_item = QTableWidgetItem(date)
            date_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
            date_item.setFlags(date_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            date_item.setBackground(QColor(255, 248, 240))
            self.orders_table.setItem(row, 3, date_item)

    def get_selected_period(self):
        """Get selected time period for dashboard"""
        period = self.dashboard_period_combo.currentText().lower().replace(" ", "_")
        if period == "custom_range":
            from_date = self.from_date_edit.date().toPyDate()
            to_date = self.to_date_edit.date().toPyDate()
            return f"custom_{from_date.strftime('%Y%m%d')}_to_{to_date.strftime('%Y%m%d')}"
        return period

    def update_dashboard_with_graphs(self, total_orders, total_revenue, top_item, top_count, avg_order,
                                     order_trend_data=None, revenue_data=None, best_sellers_data=None, orders=None):
        """Update dashboard with graphs and store data for PDF export"""
        try:
            # Store current stats for PDF generation including orders
            self.current_stats = {
                'total_orders': total_orders,
                'total_revenue': total_revenue,
                'top_item': top_item,
                'top_count': top_count,
                'avg_order': avg_order,
                'revenue_data': revenue_data if revenue_data else {'labels': [], 'values': []},
                'best_sellers_data': best_sellers_data if best_sellers_data else {'labels': [], 'values': []},
                'orders': orders if orders else []  # Store orders for PDF export
            }

            # Update stat cards
            self.update_stats_cards(total_orders, total_revenue, top_item, top_count, avg_order)

            # Clear existing graphs
            self._clear_existing_graphs()

            # Create new graphs
            if revenue_data:
                self._create_revenue_graph(revenue_data)
            if best_sellers_data:
                self._create_best_sellers_graph(best_sellers_data)

        except Exception as e:
            print(f"Error updating graphs: {e}")
            import traceback
            traceback.print_exc()

    def _clear_existing_graphs(self):
        """Safely clear existing graph widgets"""
        try:
            graph_widgets = ['revenue_graph_widget', 'best_sellers_graph_widget']

            for widget_name in graph_widgets:
                widget = getattr(self, widget_name, None)
                if widget and widget.layout():
                    layout = widget.layout()
                    for i in range(layout.count() - 1, 0, -1):
                        item = layout.itemAt(i)
                        if item and item.widget():
                            widget_to_remove = item.widget()
                            try:
                                layout.removeWidget(widget_to_remove)
                                widget_to_remove.setParent(None)
                                widget_to_remove.deleteLater()
                            except Exception as e:
                                print(f"Error removing widget: {e}")
        except Exception as e:
            print(f"Error clearing graphs: {e}")

    def _create_revenue_graph(self, data):
        """Create total revenue graph"""
        try:
            # Remove placeholder
            layout = self.revenue_graph_widget.layout()
            if layout is None:
                return

            placeholder = None
            for i in range(layout.count()):
                item = layout.itemAt(i)
                if item and item.widget() and isinstance(item.widget(), QLabel):
                    widget_text = item.widget().text()
                    if widget_text == "Loading graph...":
                        placeholder = item.widget()
                        break

            if placeholder is not None:
                layout.removeWidget(placeholder)
                placeholder.deleteLater()

            # Create pyqtgraph widget
            graph_widget = pg.PlotWidget()
            graph_widget.setBackground('w')
            graph_widget.setTitle("Total Revenue", color='#8B4513', size='16pt')
            graph_widget.setLabel('left', 'Revenue (₱)', color='#8B4513', size='12pt')

            # Set x-axis label based on time period
            period = self.get_selected_period()
            if period == "daily":
                x_label = "Days"
            elif period == "weekly":
                x_label = "Weeks"
            elif period == "monthly":
                x_label = "Months"
            elif period == "yearly":
                x_label = "Years"
            else:
                x_label = "Time Period"

            graph_widget.setLabel('bottom', x_label, color='#8B4513', size='12pt')
            graph_widget.showGrid(x=True, y=True, alpha=0.3)

            # Set axis colors
            graph_widget.getAxis('left').setPen(pg.mkPen(color='#8B4513', width=2))
            graph_widget.getAxis('bottom').setPen(pg.mkPen(color='#8B4513', width=2))

            # Create line graph
            x = np.arange(len(data['labels']))
            graph_widget.plot(x, data['values'], pen=pg.mkPen(color='#8B4513', width=4),
                              symbol='o', symbolSize=12, symbolBrush='#8B4513')

            # Set x-axis ticks
            graph_widget.getAxis('bottom').setTicks([list(enumerate(data['labels']))])

            layout.addWidget(graph_widget)

        except Exception as e:
            print(f"Error creating revenue graph: {e}")
            import traceback
            traceback.print_exc()

    def _create_best_sellers_graph(self, data):
        """Create best sellers graph with improved text handling"""
        try:
            # Remove placeholder
            layout = self.best_sellers_graph_widget.layout()
            if layout is None:
                return

            placeholder = None
            for i in range(layout.count()):
                item = layout.itemAt(i)
                if item and item.widget() and isinstance(item.widget(), QLabel):
                    widget_text = item.widget().text()
                    if widget_text == "Loading graph...":
                        placeholder = item.widget()
                        break

            if placeholder is not None:
                layout.removeWidget(placeholder)
                placeholder.deleteLater()

            # Create a container widget with proper layout
            container = QWidget()
            container_layout = QVBoxLayout(container)
            container_layout.setContentsMargins(0, 0, 0, 0)
            container_layout.setSpacing(10)

            # Title
            title_label = QLabel("Best Sellers")
            title_label.setStyleSheet("""
                QLabel {
                    color: #A0522D;
                    font-size: 16px;
                    font-weight: bold;
                    padding: 5px;
                }
            """)
            title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            container_layout.addWidget(title_label)

            # Create scroll area for best sellers
            scroll_area = QScrollArea()
            scroll_area.setWidgetResizable(True)
            scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
            scroll_area.setStyleSheet("""
                QScrollArea {
                    border: none;
                    background-color: transparent;
                }
                QScrollBar:vertical {
                    border: none;
                    background: #F5F5F5;
                    width: 8px;
                    border-radius: 4px;
                    margin: 0px;
                }
                QScrollBar::handle:vertical {
                    background: #D4B896;
                    border-radius: 4px;
                    min-height: 20px;
                }
                QScrollBar::handle:vertical:hover {
                    background: #C4A886;
                }
                QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                    height: 0px;
                }
            """)

            # Create content widget
            content_widget = QWidget()
            content_layout = QVBoxLayout(content_widget)
            content_layout.setSpacing(5)
            content_layout.setContentsMargins(10, 5, 10, 5)
            content_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

            # Check if we have data
            labels = data.get('labels', [])
            values = data.get('values', [])

            if not labels or not values:
                # Show empty state
                empty_label = QLabel("No best sellers data available")
                empty_label.setStyleSheet("""
                    QLabel {
                        color: #A88C6C;
                        font-size: 14px;
                        font-style: italic;
                        padding: 20px;
                    }
                """)
                empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                content_layout.addWidget(empty_label)
            else:
                # Limit to top 5 items
                max_items = min(5, len(labels))

                # Create best seller items with proper text handling
                for i in range(max_items):
                    item_name = str(labels[i])
                    quantity = int(values[i]) if i < len(values) else 0

                    # Create item widget
                    item_widget = QWidget()
                    item_widget.setFixedHeight(45)
                    item_widget.setStyleSheet("""
                        QWidget {
                            background-color: #FFF8F0;
                            border-radius: 8px;
                            border: 1px solid #E8D4B8;
                        }
                        QWidget:hover {
                            background-color: #F5E6D3;
                            border: 1px solid #D4B896;
                        }
                    """)

                    item_layout = QHBoxLayout(item_widget)
                    item_layout.setContentsMargins(10, 5, 10, 5)
                    item_layout.setSpacing(10)

                    # Rank
                    rank_label = QLabel(f"{i + 1}.")
                    rank_label.setStyleSheet("""
                        QLabel {
                            color: #8B4513;
                            font-size: 14px;
                            font-weight: bold;
                            min-width: 25px;
                        }
                    """)
                    item_layout.addWidget(rank_label)

                    # Item name with smart truncation
                    name_label = QLabel()

                    # Determine optimal display length based on available space
                    max_display_length = 25  # Base length

                    # Adjust based on actual text
                    if len(item_name) > max_display_length:
                        # Truncate with ellipsis
                        display_name = item_name[:max_display_length] + "..."
                        # Set tooltip for full name
                        name_label.setToolTip(f"{item_name}\nSold: {quantity} units")
                    else:
                        display_name = item_name
                        # Still show quantity in tooltip
                        name_label.setToolTip(f"Sold: {quantity} units")

                    name_label.setText(display_name)
                    name_label.setStyleSheet("""
                        QLabel {
                            color: #6B3410;
                            font-size: 13px;
                            font-weight: 500;
                        }
                    """)
                    name_label.setWordWrap(True)  # Enable word wrapping
                    name_label.setMinimumWidth(150)  # Minimum width
                    item_layout.addWidget(name_label, 1)  # Add stretch factor

                    # Quantity badge
                    qty_widget = QWidget()
                    qty_widget.setFixedSize(45, 25)
                    qty_widget.setStyleSheet("""
                        QWidget {
                            background-color: #A0522D;
                            border-radius: 4px;
                        }
                    """)

                    qty_layout = QVBoxLayout(qty_widget)
                    qty_layout.setContentsMargins(0, 0, 0, 0)

                    qty_label = QLabel(f"{quantity:,}")
                    qty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                    qty_label.setStyleSheet("""
                        QLabel {
                            color: white;
                            font-size: 12px;
                            font-weight: bold;
                        }
                    """)
                    qty_layout.addWidget(qty_label)

                    item_layout.addWidget(qty_widget)
                    content_layout.addWidget(item_widget)

                # Add stretch if fewer than 5 items
                if max_items < 5:
                    content_layout.addStretch(1)

            # Set content widget
            scroll_area.setWidget(content_widget)
            container_layout.addWidget(scroll_area)

            # Add container to layout
            layout.addWidget(container)

        except Exception as e:
            print(f"Error creating best sellers graph: {e}")
            import traceback
            traceback.print_exc()

            # Fallback: Show error message
            error_label = QLabel("Unable to display best sellers")
            error_label.setStyleSheet("""
                QLabel {
                    color: #D32F2F;
                    font-size: 14px;
                    font-weight: bold;
                    padding: 20px;
                }
            """)
            error_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(error_label)

    def export_to_pdf(self):
        """Export current dashboard data to PDF with orders"""
        try:
            # Get current period
            period = self.dashboard_period_combo.currentText()

            # Prepare stats data for PDF including orders
            stats_data = {
                'total_orders': self.current_stats.get('total_orders', 0),
                'total_revenue': self.current_stats.get('total_revenue', 0.0),
                'top_item': self.current_stats.get('top_item', 'N/A'),
                'top_count': self.current_stats.get('top_count', 0),
                'avg_order': self.current_stats.get('avg_order', 0.0),
                'revenue_data': self.current_stats.get('revenue_data', {'labels': [], 'values': []}),
                'best_sellers_data': self.current_stats.get('best_sellers_data', {'labels': [], 'values': []}),
                'orders': self.current_stats.get('orders', [])  # Include orders in PDF
            }

            # Ask user where to save
            default_filename = f"DealOrNoodle_Report_{period}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            filename, _ = QFileDialog.getSaveFileName(
                self,
                "Save Report As",
                default_filename,
                "PDF Files (*.pdf)"
            )

            if filename:
                # Ensure .pdf extension
                if not filename.endswith('.pdf'):
                    filename += '.pdf'

                try:
                    # Import and use the PDF generator
                    from utils.pdf_generator import PDFReportGenerator
                    generator = PDFReportGenerator()
                    generator.generate_report(filename, period, stats_data)

                    # Show success message
                    QMessageBox.information(
                        self,
                        "Export Successful",
                        f"Report has been exported successfully to:\n{filename}"
                    )

                    # Ask if user wants to open the file
                    reply = QMessageBox.question(
                        self,
                        "Open Report",
                        "Would you like to open the report now?",
                        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                    )

                    if reply == QMessageBox.StandardButton.Yes:
                        # Open PDF with default application
                        if platform.system() == 'Windows':
                            os.startfile(filename)
                        elif platform.system() == 'Darwin':  # macOS
                            subprocess.run(['open', filename])
                        else:  # Linux
                            subprocess.run(['xdg-open', filename])

                except ImportError as e:
                    QMessageBox.critical(
                        self,
                        "Missing Dependencies",
                        f"PDF generation requires the 'reportlab' library.\n\n"
                        f"Please install it using:\npip install reportlab\n\n"
                        f"Error: {str(e)}"
                    )

        except Exception as e:
            QMessageBox.critical(
                self,
                "Export Error",
                f"Failed to export report:\n\n{str(e)}"
            )

            import traceback
            traceback.print_exc()