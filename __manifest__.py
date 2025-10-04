{
    'name': 'Real Estate Management',
    'version': '1.0',
    'category': 'Real Estate',
    'summary': 'Manage real estate properties, transactions and invoices',
    'depends': ['base', 'mail', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/real_estate_views.xml',        # Properties views
        'views/property_type_views.xml',      # Property Types views
        'views/transaction_views.xml',        # Transactions views
        'views/invoice_views.xml',            # Invoices views
        'views/menu_views.xml',               # Menus
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}