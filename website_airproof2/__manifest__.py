{
    'name': 'Airproof Theme',
    'description': 'Airproof Theme - Drones, modelling, camera',
    'category': 'Website/Theme',
    'version': '1.0',
    'author': 'Your Name',
    'license': 'LGPL-3',
    # Odoo 20: the wishlist is included in website_sale
    'depends': ['website_sale'],
    'data': [
        # Options
        'data/presets.xml',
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
