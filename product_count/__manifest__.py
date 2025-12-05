# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Product Count',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sale',
    'depends' : ['base','mail','sale','product','purchase'],
    'data': [
            'views/product_views.xml',
    ],



    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}