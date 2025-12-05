# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Product POS',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Point of Sale',
    'depends' : ['base','mail','sale','product','point_of_sale'],
    'data': [
        'views/product_template_views.xml',
        'views/res.config.settings.xml',
    ],

    'assets': {
           'point_of_sale._assets_pos': [
               'product_pos/static/src/js/custom_pos_receipt.js',
               'product_pos/static/src/xml/custom_pos_reciept.xml',
               'product_pos/static/src/xml/custom_pos_product.xml',
               'product_pos/static/src/js/custom_pos_product.js',
               'product_pos/static/src/xml/custom_product_receipt.xml'


           ],
            },

    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}