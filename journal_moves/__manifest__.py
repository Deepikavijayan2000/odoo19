
# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Journal Moves',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','sale_management','purchase','account'],
    'data': [
        'security/ir.model.access.csv',
        'wizard/transfer_amount_views.xml',
        'views/account_move_views.xml',

    ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}