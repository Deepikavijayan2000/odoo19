# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Vendor Supply',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','purchase'],
    'data': [
        'views/purchase_views.xml',

    ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}