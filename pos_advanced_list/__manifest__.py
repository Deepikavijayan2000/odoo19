
# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'POS List',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','point_of_sale','product'],
    'data': [

    ],
    'assets': {
            'point_of_sale._assets_pos': [
                'pos_advanced_list/static/src/overrides/components/product_popup/product_popup.js',
                'pos_advanced_list/static/src/overrides/components/product_popup/product_popup.xml',
                'pos_advanced_list/static/src/app/screens/product_list/product_list.js',
                'pos_advanced_list/static/src/app/screens/product_list/product_list.xml',
                'pos_advanced_list/static/src/app/screens/product_list/product_line/product_line.js',
                'pos_advanced_list/static/src/app/screens/product_list/product_line/product_line.xml',
                'pos_advanced_list/static/src/xml/new_button.xml',
                'pos_advanced_list/static/src/js/navbar.js',

            ]
        },
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}