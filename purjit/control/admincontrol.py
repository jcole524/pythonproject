from PyQt6.QtCore import QObject
from PyQt6.QtWidgets import QMessageBox
from model.adminmodel import AdminModel
from view.admindashboardview import AdminDashboard
import datetime
from datetime import timedelta
from collections import defaultdict


class AdminController(QObject):
    """
    Controller Layer - All business logic and data processing
    Coordinates between Model (data) and View (UI)
    """

    def __init__(self, admin_data):
        super().__init__()
        print(f"\n🔵 AdminController.__init__() for admin: {admin_data.get('full_name')}")

        self.admin_data = admin_data
        self.model = AdminModel()
        self.view = AdminDashboard(admin_data)

        self._connect_signals()
        self._load_all_data()

    def _connect_signals(self):
        """Connect view signals to controller"""
        self.view.logout_clicked.connect(self.handle_logout)
        self.view.refresh_requested.connect(self._load_all_data)
        self.view.toggle_availability.connect(self.handle_toggle_availability)
        self.view.date_range_changed.connect(self.handle_date_range_changed)

    def _load_all_data(self):
        """Load all dashboard data with graphs and orders"""
        try:
            # Get the selected date range from view
            start_date, end_date = self.view.get_selected_date_range()

            print(f"\n📊 Loading data from {start_date} to {end_date}")

            # Get raw data from model based on date range
            orders_data = self._fetch_orders_for_date_range(start_date, end_date)
            order_items_data = self._fetch_order_items_for_date_range(start_date, end_date)

            # Calculate statistics from raw data
            stats = self._calculate_statistics(orders_data, order_items_data)

            # Get graph data
            revenue_data = self._prepare_revenue_graph_data(start_date, end_date, orders_data)
            best_sellers_data = self._prepare_best_sellers_graph_data(order_items_data)

            # Format orders for display
            formatted_orders = self._format_orders_for_display(orders_data)
            print(f"  Orders for period: {len(formatted_orders)} orders")

            # Update dashboard
            self.view.update_dashboard_with_graphs(
                stats['total_orders'],
                stats['total_revenue'],
                stats['top_item'],
                stats['top_count'],
                stats['avg_order'],
                None,
                revenue_data,
                best_sellers_data,
                formatted_orders
            )

            # Load and display menu items
            menu_items = self.model.get_all_menu_items()
            print(f"  Menu Items: {len(menu_items)} items loaded")
            self.view.populate_menu_table(menu_items)

            # Populate orders table
            self.view.populate_orders_table(formatted_orders)

            print(f"✅ Dashboard data loaded successfully")

        except Exception as e:
            print(f"\n❌ Error loading dashboard: {e}")
            import traceback
            traceback.print_exc()
            try:
                if self.view and hasattr(self.view, 'isVisible'):
                    QMessageBox.critical(
                        self.view,
                        "Error",
                        f"Failed to load dashboard data:\n\n{str(e)}"
                    )
            except:
                pass

    def handle_date_range_changed(self, period, start_date, end_date):
        """Handle custom date range selection"""
        print(f"📅 Date range changed: {period} from {start_date} to {end_date}")
        # The data will be reloaded when refresh_requested is emitted

    # ========== DATA FETCHING METHODS ==========

    def _fetch_orders_for_date_range(self, start_date, end_date):
        """Fetch orders from model based on date range"""
        if start_date is None and end_date is None:
            # All time
            return self.model.get_all_orders()
        else:
            # Between dates (includes custom range)
            return self.model.get_orders_between_dates(start_date, end_date)

    def _fetch_order_items_for_date_range(self, start_date, end_date):
        """Fetch order items from model based on date range"""
        if start_date is None and end_date is None:
            # All time
            return self.model.get_all_order_items_with_orders()
        else:
            # Between dates (includes custom range)
            return self.model.get_order_items_between_dates(start_date, end_date)

    # ========== BUSINESS LOGIC - STATISTICS CALCULATIONS ==========

    def _calculate_statistics(self, orders_data, order_items_data):
        """Calculate all statistics from raw data"""
        # Calculate total orders
        total_orders = len(orders_data)

        # Calculate total revenue
        total_revenue = sum(float(order.get('total_amount', 0)) for order in orders_data)

        # Calculate average order value
        avg_order = total_revenue / total_orders if total_orders > 0 else 0.0

        # Calculate top selling item
        top_item, top_count = self._calculate_top_selling_item(order_items_data)

        return {
            'total_orders': total_orders,
            'total_revenue': total_revenue,
            'avg_order': avg_order,
            'top_item': top_item,
            'top_count': top_count
        }

    def _calculate_top_selling_item(self, order_items_data):
        """Calculate the top selling item from order items data"""
        if not order_items_data:
            return "No Data", 0

        # Aggregate quantities by item
        item_quantities = defaultdict(int)
        item_names = {}

        for item in order_items_data:
            menu_item_id = item['menu_item_id']
            item_name = item['item_name']
            quantity = item['quantity']

            item_quantities[menu_item_id] += quantity
            item_names[menu_item_id] = item_name

        # Find top item
        if not item_quantities:
            return "No Data", 0

        top_item_id = max(item_quantities.keys(), key=lambda x: item_quantities[x])
        top_item_name = item_names[top_item_id]
        top_item_count = item_quantities[top_item_id]

        return top_item_name, top_item_count

    # ========== BUSINESS LOGIC - GRAPH DATA PREPARATION ==========

    def _prepare_revenue_graph_data(self, start_date, end_date, orders_data):
        """Prepare revenue data for graphs based on date range"""
        if not start_date or not end_date:
            # Default to monthly view if no dates specified
            return self._prepare_monthly_revenue_data(orders_data, months=6)

        # Calculate date difference
        date_diff = (end_date - start_date).days

        # Choose appropriate grouping based on date range
        if date_diff <= 31:
            # 1 month or less: Show daily
            return self._prepare_daily_revenue_data_for_range(start_date, end_date, orders_data)
        elif date_diff <= 180:
            # Up to 6 months: Show weekly
            return self._prepare_weekly_revenue_data_for_range(start_date, end_date, orders_data)
        elif date_diff <= 730:
            # Up to 2 years: Show monthly
            return self._prepare_monthly_revenue_data_for_range(start_date, end_date, orders_data)
        else:
            # More than 2 years: Show yearly
            return self._prepare_yearly_revenue_data_for_range(start_date, end_date, orders_data)

    def _prepare_daily_revenue_data_for_range(self, start_date, end_date, orders_data):
        """Prepare daily revenue data for a specific date range"""
        # Generate all dates in range
        dates = []
        labels = []
        current_date = start_date

        while current_date <= end_date:
            dates.append(current_date.strftime('%Y-%m-%d'))
            labels.append(current_date.strftime('%m/%d'))
            current_date += timedelta(days=1)

        # Aggregate revenue by date
        revenue_by_date = defaultdict(float)
        for order in orders_data:
            order_date = order['order_date']
            date_str = order_date.strftime('%Y-%m-%d')
            revenue_by_date[date_str] += float(order.get('total_amount', 0))

        # Build values array
        values = [revenue_by_date.get(date, 0.0) for date in dates]

        return {'labels': labels, 'values': values}

    def _prepare_weekly_revenue_data_for_range(self, start_date, end_date, orders_data):
        """Prepare weekly revenue data for a specific date range"""
        # Group orders by week
        weeks_data = defaultdict(float)
        week_labels = []

        # Calculate week starts
        current_week_start = start_date - timedelta(days=start_date.weekday())
        week_counter = 1
        week_map = {}

        while current_week_start <= end_date:
            week_end = current_week_start + timedelta(days=6)
            week_label = f"Week {week_counter}"
            week_key = current_week_start.strftime('%Y-%m-%d')

            week_labels.append(week_label)
            week_map[week_key] = week_label
            weeks_data[week_label] = 0.0

            current_week_start += timedelta(days=7)
            week_counter += 1

        # Aggregate revenue by week
        for order in orders_data:
            order_date = order['order_date']
            # Find which week this order belongs to
            week_start = order_date - timedelta(days=order_date.weekday())
            week_key = week_start.strftime('%Y-%m-%d')

            if week_key in week_map:
                week_label = week_map[week_key]
                weeks_data[week_label] += float(order.get('total_amount', 0))

        values = [weeks_data[label] for label in week_labels]

        return {'labels': week_labels, 'values': values}

    def _prepare_monthly_revenue_data_for_range(self, start_date, end_date, orders_data):
        """Prepare monthly revenue data for a specific date range"""
        # Generate month labels
        labels = []
        month_keys = []

        current = start_date.replace(day=1)
        end_month = end_date.replace(day=1)

        while current <= end_month:
            labels.append(current.strftime('%b %Y'))
            month_keys.append(current.strftime('%Y-%m'))

            # Move to next month
            if current.month == 12:
                current = current.replace(year=current.year + 1, month=1)
            else:
                current = current.replace(month=current.month + 1)

        # Aggregate revenue by month
        revenue_by_month = defaultdict(float)
        for order in orders_data:
            order_date = order['order_date']
            month_key = order_date.strftime('%Y-%m')
            revenue_by_month[month_key] += float(order.get('total_amount', 0))

        # Build values array
        values = [revenue_by_month.get(month, 0.0) for month in month_keys]

        return {'labels': labels, 'values': values}

    def _prepare_yearly_revenue_data_for_range(self, start_date, end_date, orders_data):
        """Prepare yearly revenue data for a specific date range"""
        # Generate year range
        start_year = start_date.year
        end_year = end_date.year

        year_list = list(range(start_year, end_year + 1))

        # Aggregate revenue by year
        revenue_by_year = defaultdict(float)
        for order in orders_data:
            order_date = order['order_date']
            year = order_date.year
            revenue_by_year[year] += float(order.get('total_amount', 0))

        labels = [str(year) for year in year_list]
        values = [revenue_by_year.get(year, 0.0) for year in year_list]

        return {'labels': labels, 'values': values}

    def _prepare_monthly_revenue_data(self, orders_data, months=6):
        """Prepare monthly revenue data for the last N months (fallback)"""
        # Generate month labels
        labels = []
        month_keys = []
        current = datetime.datetime.now()

        for i in range(months):
            month_date = current - timedelta(days=30 * i)
            month_date = month_date.replace(day=1)
            labels.insert(0, month_date.strftime('%b'))
            month_keys.insert(0, month_date.strftime('%Y-%m'))

        # Aggregate revenue by month
        revenue_by_month = defaultdict(float)
        for order in orders_data:
            order_date = order['order_date']
            month_key = order_date.strftime('%Y-%m')
            revenue_by_month[month_key] += float(order.get('total_amount', 0))

        # Build values array
        values = [revenue_by_month.get(month, 0.0) for month in month_keys]

        # Use sample data if all zeros
        if all(v == 0 for v in values):
            values = [120000, 135000, 140000, 145000, 155000, 160000]

        return {'labels': labels, 'values': values}

    def _prepare_best_sellers_graph_data(self, order_items_data, limit=5):
        """Prepare best sellers data from order items"""
        if not order_items_data:
            return {
                'labels': ["Spaghetti", "Pizza", "Burger", "Fries", "Salad"],
                'values': [25, 18, 15, 12, 8]
            }

        # Aggregate quantities by item
        item_quantities = defaultdict(int)
        item_names = {}

        for item in order_items_data:
            menu_item_id = item['menu_item_id']
            item_name = item['item_name']
            quantity = item['quantity']

            item_quantities[menu_item_id] += quantity
            item_names[menu_item_id] = item_name

        # Sort by quantity and get top N
        sorted_items = sorted(
            item_quantities.items(),
            key=lambda x: x[1],
            reverse=True
        )[:limit]

        if not sorted_items:
            return {
                'labels': ["Spaghetti", "Pizza", "Burger", "Fries", "Salad"],
                'values': [25, 18, 15, 12, 8]
            }

        labels = [item_names[item_id] for item_id, _ in sorted_items]
        values = [quantity for _, quantity in sorted_items]

        return {'labels': labels, 'values': values}

    # ========== BUSINESS LOGIC - DATA FORMATTING ==========

    def _format_orders_for_display(self, orders_data):
        """Format orders data for display in the table"""
        formatted_orders = []

        for order in orders_data:
            order_id = order['id']
            order_number = order['order_number']
            total = float(order.get('total_amount', 0))

            # Format date
            order_date = order['order_date']
            if isinstance(order_date, datetime.datetime):
                formatted_date = order_date.strftime('%b %d, %Y %H:%M')
            else:
                formatted_date = str(order_date)

            # Get items for this order from model
            items = self.model.get_order_items_by_order_id(order_id)
            items_str = self._format_order_items_string(items)

            formatted_orders.append((
                str(order_number),
                items_str,
                f"{total:.2f}",
                formatted_date,
                "Completed"
            ))

        return formatted_orders

    def _format_order_items_string(self, items):
        """Format order items into a single line string"""
        if not items:
            return "No items"

        items_list = []
        total_items = 0

        for item in items:
            item_name = item.get('name', 'Item')
            quantity = item.get('quantity', 0)
            items_list.append(f"{item_name} x{quantity}")
            total_items += quantity

        items_str = ", ".join(items_list)

        if total_items > 0:
            items_str += f" | Total: {total_items} items"

        return items_str

    # ========== EVENT HANDLERS ==========

    def handle_toggle_availability(self, item_id, new_status):
        """Handle toggling menu item availability"""
        try:
            # Call model to update database
            success = self.model.set_menu_item_availability(item_id, new_status)

            if success:
                status_text = "available" if new_status else "sold out"
                print(f"✅ Item {item_id} marked as {status_text}")

                QMessageBox.information(
                    self.view,
                    "Success",
                    f"Menu item has been marked as {status_text}!"
                )

                # Refresh menu items display
                menu_items = self.model.get_all_menu_items()
                self.view.populate_menu_table(menu_items)
            else:
                QMessageBox.warning(
                    self.view,
                    "Error",
                    "Failed to update menu item status."
                )

        except Exception as e:
            print(f"Error toggling availability: {e}")
            QMessageBox.critical(
                self.view,
                "Error",
                f"An error occurred:\n\n{str(e)}"
            )

    def handle_logout(self):
        """Handle logout"""
        reply = QMessageBox.question(
            self.view,
            "Confirm Logout",
            "Are you sure you want to logout?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.view.close()

    def show(self):
        """Show the admin dashboard"""
        print(f"🔵 AdminController.show() called")
        self.view.show()