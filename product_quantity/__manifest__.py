# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Product Quantity',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','purchase','stock','product'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_quantity.xml',
        'views/product_quantity_menu.xml',
        'views/purchase_views.xml',
    ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}