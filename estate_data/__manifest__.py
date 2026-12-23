{
    "name": "Real Estate Data",
    "depends": [
        "base",
        "base_import_module",
        "website",
    ],
    "data": [
        "models/estate_property_type.xml",
        "models/estate_property_tag.xml",
        "models/estate_property.xml",
        "models/estate_property_offer.xml",
        "security/ir.access.csv",
        "actions/estate_server_actions.xml",
        "views/estate_property_views.xml",
        "actions/estate_actions.xml",
        "views/estate_menus.xml",
    ],
    "license": "LGPL-3",
    "application": True,
}