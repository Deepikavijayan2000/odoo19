# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Systray Icon',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'depends' : ['base',],
    'data': [
        'security/ir.model.access.csv',

    ],
    'assets': {
       'web.assets_backend': [
           'systray_icon/static/src/xml/systray_icon.xml',
           'systray_icon/static/src/js/systray_icon.js',



       ],
    },

    'installable': True,
    'license': 'LGPL-3',
}