# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from reportlab.lib.colors import firebrick

from odoo import fields,models
class TaskTemplate(models.Model):
    _name = "task.template"
    _description = "Task Template"
    _inherit = ['mail.thread','mail.activity.mixin']


    name = fields.Char(string="Name")
    customer_id = fields.Many2one("res.partner","Customer")
    company_id = fields.Many2one(
        comodel_name='res.company',
        required=True, index=True,
        default=lambda self: self.env.company)
    assignee_ids = fields.Many2many("res.users",string="Assignees")
    deadline = fields.Date(string="Deadline")
    description = fields.Text(string="Description")
    project_template_id = fields.Many2one("project.template","Project Template")
    project_ids = fields.Many2many("project.project",string="Project")
    parent_id = fields.Many2one("task.template",
                                "Parent Task")
    child_ids = fields.One2many("task.template",
                                "parent_id",
                                "Sub Task")
    task_id = fields.Many2one("project.task","Task")
    task_count =  fields.Integer("Task",compute="get_task_count")
    priority = fields.Selection([
        ('0', 'Low priority'),
        ('1', 'Medium priority'),
        ('2', 'High priority'),
        ('3', 'Urgent'),
    ], default='0', index=True, string="Priority", tracking=True)

    def action_create_task_template(self):
        print("lll",self.project_ids)
        if not self.project_ids:
            task = self.env['project.task'].create({
                    "name" : self.name,
                    "project_id" : self.project_template_id.id,
                    'task_tmpl_id' : self.id,
                    'priority' : self.priority,
            })
        else:
            for rec in self.project_ids:
                task = self.env['project.task'].create({
                    "name": rec.name,
                    "project_id": rec.id,
                    'task_tmpl_id': self.id,
                    'priority' : self.priority,
                })


        print(task,"task")
        return {
            'type': 'ir.actions.act_window',
            'name': 'Create Task',
            'view_mode': 'form',
            'res_model': 'project.task',
            'res_id': task.id,
        }
    def action_get_template_count(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Task',
            'view_mode': 'list,form',
            'res_model': 'project.task',
            'domain': [('task_tmpl_id.id', '=', self.id)],
            'context': "{'create': False}"
        }
    def get_task_count(self):
        for record in self:
            record.task_count = self.env['project.task'].search_count(
                [('task_tmpl_id.id', '=', self.id)])





