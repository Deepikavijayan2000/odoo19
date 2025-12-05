# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Approval Block',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','purchase','product'],
    'data': [
        'security/ir.model.access.csv',
        'data/approval_block_data.xml',
        'views/approval_block_view.xml',
        'views/purchase_views.xml',
        'views/approval_block_menu.xml',
    ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}