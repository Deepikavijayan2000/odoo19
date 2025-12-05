# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Project Template',
    'version': '1.0',
    'sequence':1,
    'author':'Deepika',
    'category': 'Sales',
    'depends' : ['base','mail','project'],
    'data': [
        'security/ir.model.access.csv',
        'data/user_data.xml',
        'views/task_template_views.xml',
        'views/project_project_views.xml',
        'views/project_task_views.xml',
        'views/project_template_views.xml',
    ],
    'installable': True,
    'application':True,
    'license': 'LGPL-3',
}