{
    'name': 'Real Estate',
    'category': 'Real Estate/Brokerage',
    'depends': ['base'],
    'application': True,
    'author': 'Odoo S.A.',
    'license': 'LGPL-3',
    'data': [
        'security/security.xml',  
        'security/ir.access.csv',
        'views/estate_property_views.xml',
        'views/estate_property_offer_views.xml',
        'views/estate_property_type_views.xml',
        'views/estate_property_tag_views.xml',
        'views/estate_menus.xml',
        'views/res_users_views.xml',
        'data/estate.property.type.csv',
        "report/estate_property_templates.xml",
        "report/estate_property_reports.xml",
    ],
    'demo': [
        'demo/demo_data.xml',
    ],
}
