{
    'name': 'Airproof Theme',
    'description': 'Airproof Theme - Drones, modelling, camera',
    'category': 'Website/Theme',
    'version': '1.0',
    'author': 'Your Name',
    'license': 'LGPL-3',
    'depends': ['website_sale', 'website_blog', 'website_mass_mailing'],
    'data': [
        'data/presets.xml',
        'data/images.xml',
        'data/website.xml',
        'data/menu.xml',
        'views/website_templates.xml',
        'views/website_sale_templates.xml',
        'views/website_footer_templates.xml',
        'views/snippets/s_airproof2_carousel.xml',
        'views/snippets/snippets.xml',
        'views/snippets/s_dynamic_products.xml',
        'data/shapes.xml',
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
            'website_airproof2/static/src/scss/layout/header.scss',
            'website_airproof2/static/src/scss/snippets/carousel.scss',
            'website_airproof2/static/src/scss/snippets/products.scss',
            'website_airproof2/static/src/scss/components/mouse_follower.scss',
            'website_airproof2/static/src/snippets/s_airproof2_carousel/000.scss',
            'website_airproof2/static/src/js/mouse_follower.js',
        ],
        'website.website_builder_assets': [
            'website_airproof2/static/src/website_builder/**/*',
        ],
    },
}
