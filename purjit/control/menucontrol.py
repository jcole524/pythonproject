from PyQt6.QtCore import QObject


class MenuController(QObject):
    _instance_count = 0  # Track how many instances are created

    def __init__(self, user_data):
        super().__init__()
        MenuController._instance_count += 1
        print(f"\n🔴 MenuController.__init__() - Instance #{MenuController._instance_count}")

        self.user_data = user_data

        # Import inside __init__ to avoid circular imports
        try:
            from model.menumodel import MenuModel
            from view.menuview import MenuView

            self.model = MenuModel()
            self.view = MenuView()
            print("✅ Successfully imported MenuModel and MenuView")
        except ImportError as e:
            print(f"❌ Import error: {e}")
            import traceback
            traceback.print_exc()
            raise

        self._has_been_shown = False  # Track if shown

        self._connect_signals()
        self._load_initial_data()

    def _connect_signals(self):
        """Connect view signals to controller methods"""
        if hasattr(self.view, 'category_changed'):
            self.view.category_changed.connect(self.handle_category_change)

    def _load_initial_data(self):
        """Load initial menu data"""
        categories = self.model.get_categories()

        if categories:
            if hasattr(self.view, 'populate_categories'):
                self.view.populate_categories(categories)

            if categories:
                self.handle_category_change(categories[0]['id'])

    def handle_category_change(self, category_id):
        """Handle category selection change"""
        items = self.model.get_menu_items_by_category(category_id)

        if hasattr(self.view, 'populate_menu_items'):
            self.view.populate_menu_items(items)

    def show(self):
        """Show the menu view - ONLY ONCE"""
        if not self._has_been_shown:
            print(f"✅ MenuController.show() called - Showing for the FIRST time")
            self._has_been_shown = True
            self.view.show()
        else:
            print(f"⚠️ MenuController.show() called - Already shown, ignoring")