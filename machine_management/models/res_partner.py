# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from email.policy import default

from odoo import api, fields, models
class ResPartner(models.Model):
    _inherit = 'res.partner'


    machine_count=fields.Integer(string="Machine Count ",
                                 compute = "compute_machine_count",
                                 )
    machine_ids=fields.One2many("machine.management",
                                      "customer_id")



    def action_get_machine_count(self):
        """To create smart button transfer """
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Machines',
            'view_mode': 'list,form',
            'res_model': 'machine.management',
            'domain': [('customer_id', '=', self.id)],
            'context': "{'create': False}"
        }

    def compute_machine_count(self):
        """To count the machines for customer"""
        for record in self:
            record.machine_count = self.env['machine.management'].search_count(
                [('customer_id', '=', self.id)])


    def action_archive(self):
        res = super().action_archive()
        for rec in self.machine_ids:
            rec.action_archive()
        return res

    def action_unarchive(self):
        res = super().action_unarchive()
        for rec in self.machine_ids:
            rec.action_unarchive()
        return res








