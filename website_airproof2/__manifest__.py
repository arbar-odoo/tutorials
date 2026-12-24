{
    'name': 'Airproof2 Theme',
    'description': 'Airproof2 Theme - Drones, modelling, camera',
    'category': 'Website/Theme',
    'version': '1.0',
    'author': 'Your Name',
    'license': 'LGPL-3',
    # Odoo 20: the wishlist is included in website_sale
    'depends': ['website_sale', 'website_blog'],
    'data': [
        'data/presets.xml',
        'data/images.xml',
        'data/website.xml',
        'data/menu.xml',
        'data/pages/home.xml',
        'data/pages/contact.xml',
    ],
    'assets': {
        'web._assets_primary_variables': [
            'website_airproof2/static/src/scss/primary_variables.scss',
        ],
        'web._assets_frontend_helpers': [
            ('prepend', 'website_airproof2/static/src/scss/bootstrap_overridden.scss'),
        ],
        'web.assets_frontend': [
            'website_airproof2/static/src/scss/font.scss',
        ],
    },
}
