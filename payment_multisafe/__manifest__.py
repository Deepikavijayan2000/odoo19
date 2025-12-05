# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'MultiSafe Payment',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Invoicing',
    'depends' : ['payment'],
    'data': [
        'views/payment_multisafe_templates.xml',
        'views/payment_provider_views.xml',

        'data/payment_method_data.xml',
        'data/payment_provider_data.xml',

    ],
    'post_init_hook': 'post_init_hook',
    'uninstall_hook': 'uninstall_hook',
    'installable': True,
    'license': 'LGPL-3',
}