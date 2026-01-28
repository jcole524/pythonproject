def __init__(self, admin_data):
    super().__init__()
    self.admin_data = admin_data

    # ADD THIS:
    self.current_stats = {
        'total_orders': 0,
        'total_revenue': 0.0,
        'top_item': 'N/A',
        'top_count': 0,
        'avg_order': 0.0,
        'revenue_data': {'labels': [], 'values': []},
        'best_sellers_data': {'labels': [], 'values': []}
    }

    self.init_ui()