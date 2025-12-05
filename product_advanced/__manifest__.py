# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Product Advanced',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','sale','product','purchase'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_order_views.xml',
        'views/res_partner_views.xml',
        'views/product_views.xml',
        'views/purchase_views.xml',
        'views/product_brand_view.xml',
        'views/product_template_views.xml',
    ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}