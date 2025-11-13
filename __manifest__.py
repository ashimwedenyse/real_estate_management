{
    "name": "Estate Manager - CRM & Dashboard",
    "version": "1.0",
    "author": "Your Name",
    "license": "LGPL-3",
    "depends": ["crm", "web", "website"],
    "data": [
        "security/res_groups.xml",
        "security/ir.model.access.csv",
        "views/estate_actions.xml",
        "views/estate_property_views.xml",
        "views/estate_menus.xml",
        "views/property_templates.xml",
    ],
    "demo": [
        "demo/demo.xml",
    ],
    "assets": {
        'web.assets_backend': [
            # Dashboard Templates (XML must come before JS)
            'real_estate_management/static/src/xml/estate_property_dashboard_templates.xml',
            # Dashboard CSS
            'real_estate_management/static/src/css/style.css',
            'real_estate_management/static/src/css/style1.css',
            # Dashboard JavaScript
            'real_estate_management/static/src/js/estate_property_dashboard.js',
        ],
        "web.assets_frontend": [
            # Frontend CSS
            "real_estate_management/static/src/css/style.css",
            "real_estate_management/static/src/css/style1.css",
            # Frontend JavaScript
            "real_estate_management/static/src/js/script.js",
        ],
    },
    "installable": True,
    "application": True,
}
