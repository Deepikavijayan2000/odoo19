# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Merge Sale',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','sale_management','purchase'],
    'data': [
        'views/merge_sale_order.xml',

    ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}