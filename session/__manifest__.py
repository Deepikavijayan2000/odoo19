
# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Session',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','website'],
    'data': [
        'views/custom_shop.xml',
         'views/website_sale_views.xml',
    ],
'assets': {

        'web.assets_frontend': [
            'session/static/src/js/custom_shop.js',

        ]
    },
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}