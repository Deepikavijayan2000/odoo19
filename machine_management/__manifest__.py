# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Machine Management',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'description':'An application to manage machines',
    'category': 'Sales',
    'depends':['base','web','mail', 'product','account_payment','sale_management','website','purchase'],
    'data': [

        'security/ir_rules.xml',
        'security/groups.xml',
        'security/ir.model.access.csv',

        'report/ir_actions_report_templates.xml',
        'report/ir_actions_report.xml',
        'report/machine_transfer_report_template.xml',
        'report/machine_transfer_report.xml',

        'data/machine_management_sequence.xml',
        'data/demo_data.xml',
        'data/ir_cron_data.xml',
        'data/email_template.xml',

        'wizard/machine_transfer_report_view.xml',

        'views/account_views.xml',
        'views/machine_service_website_template.xml',
        'views/website_contact_request_template.xml',
        'views/machine_template.xml',
        'views/website_transfer_list_view.xml',
        'views/snippets/s_machine_snippets.xml',
        'views/snippets/s_machine_carousel_snippets.xml',
        'views/machine_service_website_menu.xml',
        'views/sale_order_views.xml',
        'views/res_partner_views.xml',
        'views/machine_service_view.xml',
        'views/machine_parts_view.xml',
        'views/machine_transfer_view.xml',
        'views/machine_tags_views.xml',
        'views/machine_view.xml',
        'views/machine_type_view.xml',
        'views/machine_menu.xml'
        ],
    'installable': True,
    'assets': {
        'web.assets_backend': [
                      'machine_management/static/src/js/action_manager.js',

        ],
        'web.assets_frontend': [
            'machine_management/static/src/xml/machine_highlight_template.xml',
            'machine_management/static/src/js/machine_category.js',
            'machine_management/static/src/xml/machine_carousel.xml',
            'machine_management/static/src/js/machine_dynamic_carousal.js',

        ]
    },
    'application':True,
    'license': 'LGPL-3',
}