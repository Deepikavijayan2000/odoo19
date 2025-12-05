# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Quick Task',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','sale_management','product','point_of_sale'],
    'data': [

        'views/payment_method_views.xml',

         ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}