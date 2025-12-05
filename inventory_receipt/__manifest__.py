# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'inventory_receipt',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','stock'],
    'data': [
        'data/location_data.xml',

         ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}