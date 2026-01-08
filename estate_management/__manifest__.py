{
    'name': 'Estate Management',
    'version': '1.0',
    'depends': ['base', 'sale'],
    'author': 'Saiyed Irmi',
    'category': 'Real Estate',
    'license': 'LGPL-3',
    'description': 'Manage real estate brokers, properties, and commissions.',
    'data': [
        'security/ir.model.access.csv',
        'views/menu_views.xml',
        'views/broker_views.xml',
        'views/property_views.xml',
        'views/commission_views.xml',
        'report/commission_report.xml',
        'report/commission_report_template.xml',
    ],
     'assets': {
        'web.assets_backend': [
            'estate_management/static/description/real-estate.png',
        ],
    },
    'images': ['static/description/real-estate.png'],  
    'installable': True,
    'application': True,
}