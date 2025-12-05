# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields,api
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = "sale.order"

    approval_state = fields.Selection([('none','None'),
                                       ('waiting','Waiting For Approval'),
                                       ('approved','Approved')],default='none')
    state = fields.Selection(selection_add=[('waiting','Waiting For Approval'),
                                       ('approved','Approved'),("sent",)])
    is_discount_greater = fields.Boolean(compute='compute_discount')

    def compute_discount(self):
        """TO compute the value of discount"""
        self.is_discount_greater = False
        for record in self.order_line:
            discount_limit = float(
                self.env['ir.config_parameter'].sudo().get_param(
                    'res.config.settings.discount_limit'))
            if record.discount > discount_limit:
                self.is_discount_greater = True

    def send_request(self):
        """To send request for approval"""
        self.write({'state': 'waiting',
                    'approval_state': 'waiting' })

    def approve_request(self):
        """TO approve the request"""
        self.write({'state': 'approved',
                    'approval_state':'approved'})

    def action_confirm(self):
        for record in self:
            if record.is_discount_greater and record.state != 'approved':
                raise UserError(
                    "Discount above limit. Please request manager approval first.")
        return super().action_confirm()
    def _confirmation_error_message(self):
        print("confirm")
        if self.state == 'approved':
            self.write({'state': 'draft'
                        })

        return super()._confirmation_error_message()