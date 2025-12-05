# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'employee_transfer',
    'version': '1.0',
    'sequence':2,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','hr','mail','sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'data/employee_transfer_sequence.xml',
        'views/employee_transfer_view.xml',
        'views/hr_employee_view.xml',
        'views/employee_transfer_menu.xml',
        'wizard/custom_sale_order_views.xml',
        'views/res_partner_views.xml',
        'views/sale_order_views.xml',
        'views/sale_order_menu.xml',
         ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}