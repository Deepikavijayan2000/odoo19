# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields,models

class ProjectProject(models.Model):
    _inherit = 'project.project'

    project_tmpl_id = fields.Many2one("project.template",
                                          "Project Template")
    template_count =  fields.Integer("templates",compute="get_templates_count")


    def action_create_template(self):
        print("ooo")
        project_template = self.env['project.template'].create({
            'name': self.name,
            'customer_id': self.partner_id.id,
            'project_manager_id': self.user_id.id,
            'start_date': self.date_start,
            'end_date': self.date,
            'description': self.description,
            'project_id' : self.id,

        })
        created_tasks = []

        def child_task(template_task, parent_new_task=None):
            new_task = self.env['task.template'].create({
                'name': template_task.name,
                'project_template_id': project_template.id,
                'customer_id': template_task.partner_id.id,
                'deadline': template_task.date_deadline,
                'parent_id': parent_new_task.id if parent_new_task else False,
            })

            created_tasks.append(new_task)
            print("task", created_tasks)

            for child in template_task.child_ids:
                child_task(child, new_task)
            return new_task

        for task in self.task_ids:
            child_task(task)
        project_template.write({
                'task_template_ids': [fields.Command.link(task.id)]
                for task in created_tasks
            })
        return {
            'type': 'ir.actions.act_window',
            'name': 'Create project Template',
            'view_mode': 'form',
            'res_model': 'project.template',
            'res_id' : project_template.id,
        }
    def action_get_template_count(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Project',
            'view_mode': 'list,form',
            'res_model': 'project.template',
            'domain': [('project_id.id', '=', self.id)],
            'context': "{'create': False}"
        }
    def get_templates_count(self):
        for record in self:
            record.template_count = self.env['project.template'].search_count(
                [('project_id.id', '=', self.id)])










