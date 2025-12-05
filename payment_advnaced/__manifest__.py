# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Payment Advanced',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','purchase','sale_management','stock'],
    'data': [
        'views/account_move_views.xml',
    ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}