# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields,api
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = "sale.order"



    def action_confirm(self):
        for order in self:
            error_msg = order._confirmation_error_message()
            if error_msg:
                raise UserError(error_msg)
        self.order_line._validate_analytic_distribution()
        self.write(self._prepare_confirmation_values())
        context = self.env.context.copy()
        context.pop('default_name', None)
        context.pop('default_user_id', None)
        print(context)

        self.filtered(lambda so: so._should_be_locked()).action_lock()

        if self.env.context.get('send_email'):
            self._send_order_confirmation_mail()

        return True

    def confirm_new(self):
        self._action_confirm()






