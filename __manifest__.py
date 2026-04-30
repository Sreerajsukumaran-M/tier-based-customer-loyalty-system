# -*- coding: utf-8 -*-

{
    'name': 'tier_based_loyalty_system',
    'version': '1.0',
    'category': 'Real Estate',
    'summary': 'tier based loyalty system',
    'depends': ['base','purchase'],
    'application': True,
    'installable': True,
    'sequence': 6,
 'data': [
        'security/ir.model.access.csv',
        'views/res_partner_view.xml',
        'views/sale_order_view.xml',
    ]
}
