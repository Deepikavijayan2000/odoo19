# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields,models,api
class ProjectTemplate(models.Model):
    _name="project.template"
    _description="Project Template"
    _inherit = ['mail.thread','mail.activity.mixin']


    def action_create_project_template(self):
        """To create project from template"""
        print("hhh")
        project = self.env['project.project'].create({
            'name' : self.name,
            'partner_id' : self.customer_id.id,
            'user_id' : self.project_manager_id.id,
            'date_start' : self.start_date,
            'date' : self.end_date,
            'description' :  self.description ,
            'project_tmpl_id' : self.id,

        })
        created_tasks = []
        def child_task(template_task, parent_new_task=None):
            new_task = self.env['project.task'].create({
                'name': template_task.name,
                'project_id': project.id,
                'partner_id': template_task.customer_id.id,
                'date_deadline': template_task.deadline,
                'parent_id': parent_new_task.id if parent_new_task else False,
            })
            created_tasks.append(new_task)


            print("task_map",created_tasks)

            for child in template_task.child_ids:
                child_task(child, new_task)
            return new_task

        for task in self.task_template_ids:
            child_task(task)

        return {
            'type': 'ir.actions.act_window',
            'name': 'Create project',
            'view_mode': 'form',
            'res_model': 'project.project',
            'res_id' : project.id,
        }

    @api.onchange('customer_id')
    def _default_project_manager(self):
        """To find the default user"""
        user = self.env.ref('project_template.test_user_project')
        self.update({
            'project_manager_id' : user.id
         })

    def action_get_project_count(self):
        """To get the projects from templates"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Project',
            'view_mode': 'list,form',
            'res_model': 'project.project',
            'domain': [('project_tmpl_id.id', '=', self.id)],
            'context': "{'create': False}"
        }
    def get_project_count(self):
        for record in self:
            record.project_count = self.env['project.project'].search_count(
                [('project_tmpl_id.id', '=', self.id)])



    # fields
    name = fields.Char(string="Project")
    customer_id = fields.Many2one("res.partner", "Customer")
    company_id = fields.Many2one(
        comodel_name='res.company',
        required=True, index=True,
        default=lambda self: self.env.company)
    start_date = fields.Date("start_date")
    end_date = fields.Date("end_date")
    description = fields.Text(string="Description")
    task_ids = fields.Many2many("project.task",
                                string="Task")
    task_template_ids = fields.Many2many("task.template",
                                       string="Task Template")
    project_manager_id=fields.Many2one("res.users",
                                       "Project Manager",
                                       default=_default_project_manager)
    project_id = fields.Many2one("project.project","Project")
    project_count = fields.Integer(string="Project" ,compute="get_project_count")




