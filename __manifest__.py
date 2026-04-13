# -*- coding: utf-8 -*-


{
    'name': 'Automated Purchase Order',
    'version': '1.0',
    'category': 'Automated Purchase Order',
    'summary': 'Automated Purchase Order Module',
    'depends': ['base','purchase','product'],
    'application': True,
    'installable': True,
    'sequence':8,
    'data': [
        'security/ir.model.access.csv',
        'wizard/purchase_wizard_view.xml',
        'views/product_template_view.xml',

    ]
}

