# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields,models,api
class ProjectProject(models.Model):
    _inherit = 'project.project'

    progress=fields.Float(string="Progress(%)",compute='get_task_percentage')

    def get_task_percentage(self):
        for record in self:
            stage = record.env.ref("project.project_project_stage_2")
            # completed_task = self.env['project.task'].search_count([
            #     ('project_id', '=', record.id),
            #     ('stage_id', '=', stage)
            # ])

            completed_tasks=len(record.task_ids.filtered(lambda l:l.stage_id.name == stage.name))
            print(completed_tasks)
            total_task=len(record.task_ids)
            print(total_task)

            # total_tasks = record.env['project.task'].search_count([('project_id','=',self.id)])
            record.progress = (completed_tasks / total_task) * 100