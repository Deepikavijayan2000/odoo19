# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Product Purchase Limit',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Point of Sale',
    'depends' : ['base','mail','purchase','product','point_of_sale'],
    'data': [
        'views/res_partner_views.xml'
    ],

    'assets': {
        'point_of_sale._assets_pos': [
            'pos_purchase_limit/static/src/overrides/components/customer_popup/customer_popup.js',
            'pos_purchase_limit/static/src/overrides/components/customer_popup/customer_popup.xml',
            'pos_purchase_limit/static/src/overrides/components/purchase_limit_popup/purchase_limit_popup.js',
            'pos_purchase_limit/static/src/overrides/components/purchase_limit_popup/purchase_limit_popup.xml',
            'pos_purchase_limit/static/src/js/actionpad_widget.js',
            ]
    },
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}