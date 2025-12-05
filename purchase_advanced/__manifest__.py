# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Purchase',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','purchase','product'],
    'data': [
        'views/purchase_views.xml',
        'views/res_partner_views.xml',

         ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}