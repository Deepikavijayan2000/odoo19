# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields,models

class ProjectTask(models.Model):
    _inherit = 'project.task'

    task_tmpl_id=fields.Many2one("task.template","Task template")


    def action_create_task_template(self):
        print("ppp",self.date_deadline)
        task_template = self.env['task.template'].create({
            'name' : self.name,
            'assignee_ids' : self.user_ids,
            'deadline' : self.date_deadline,
            'customer_id' : self.partner_id.id,
            'project_ids' : self.project_id,
            'task_id' : self.id,
            'priority': self.priority,

        })
        return {
            'type': 'ir.actions.act_window',
            'name': 'Create project Template',
            'view_mode': 'form',
            'res_model': 'task.template',
            'res_id': task_template.id,
        }