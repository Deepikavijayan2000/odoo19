# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields,models
from odoo.exceptions import ValidationError

class AccountMove(models.Model):
    _inherit = 'account.move'

    def action_to_open_wizard(self):
        print("ll")
        self.ensure_one()
        context = self.env.context.copy()
        context['default_account_move_id'] = self.id
        return {
            'name': ('Transfer Amount'),
            'res_model': 'transfer.amount',
            'view_mode': 'form',
            'views': [[False, 'form']],
            'target': 'new',
            'context' : context,
            'type': 'ir.actions.act_window',
        }
