# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Spotter Sale Approval',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','sale_management'],
    'data': [
        'security/groups.xml',
        'views/res_config_settings.xml',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}