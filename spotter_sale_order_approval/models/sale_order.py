# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields,api
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = "sale.order"

    is_approve_limit = fields.Boolean(string="Approve limit")
    state = fields.Selection(selection_add=[('approved', 'Approved b User1'),('approve','Approved b User2'),
                                            ("sent",)])

    @api.onchange('tax_totals')
    def _onchange_amount_total(self):

        is_limit = self.env['ir.config_parameter'].sudo().get_param(
                'res.config.settings.is_approval')
        approval_limit = float(self.env['ir.config_parameter'].sudo().get_param(
                    'res.config.settings.approval_limit'))
        print("islimit",is_limit)
        print("approval_limit",approval_limit)
        print("tax_totals",self.amount_total)

        if is_limit:
            if self.amount_total > approval_limit:
                self.is_approve_limit = True
            else:
                self.is_approve_limit = False

    def approve_request(self):
        print("pp")
        self.write({
            'state': 'approved'
        })

    def approve_request_user(self):
        print("ii")
        self.write({
            'state': 'approve'
        })
        self.is_approve_limit = False

    def _confirmation_error_message(self):
        print("confirm")
        if self.state == 'approve':
            self.write({'state': 'draft'
                        })

        return super()._confirmation_error_message()
