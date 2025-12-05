# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from email.policy import default

from odoo import models,fields,api
class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'


    approval_block_id=fields.Many2one("approval.block",string="Approval Block",compute="change_approval_block")


    @api.depends('amount_total')
    def change_approval_block(self):
        """To get limit the total amount of purchase order"""
        for record in self:
            limit = self.approval_block_id.search(
                [('limit_amount','<=',record.amount_total)],
                order="id desc",
                limit=1)
            record.write({
                'approval_block_id' : limit.id
            })
            # record.approval_block_id = limit.id

