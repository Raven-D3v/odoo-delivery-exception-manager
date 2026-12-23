{
    'name': 'Delivery Exception Manager',
    'version': '1.0',
    'category': 'Inventory',
    'summary': 'Track and resolve delivery problems',
    'description': """
        A simple delivery issue tracking system.
    """,
    'depends': ['stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/delivery_exception_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}