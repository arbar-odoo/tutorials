{
    'name': "estate",

    'summary': "summarised",

    'description': """
    Manage real estate
    """,

    'author': "arbar",
    'website': "https://www.arbar.com",

    
    'category': 'Uncategorized',
    'version': '0.1',
    'application': True,
    'installable': True,

    'depends': ['base'],

    'data': [
        'security/ir.access.csv',
        'views/estate_property_views.xml',
        'views/estate_menus.xml',
        'views/estate_property_offer_views.xml',
        'views/estate_property_type_views.xml',
        'views/estate_property_tag_views.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
}

