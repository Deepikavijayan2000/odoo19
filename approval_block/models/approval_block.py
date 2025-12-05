# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields,models
class Approvalblock(models.Model):
     _name = 'approval.block'
     _description = "Approval Block"

     name=fields.Char(string="Name",required=True)
     limit_amount=fields.Monetary(string="Limit Amount",required=True)
     company_id = fields.Many2one('res.company', 'Company', default=lambda self: self.env.company)
     currency_id = fields.Many2one('res.currency', related='company_id.currency_id')

