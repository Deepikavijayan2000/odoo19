# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from email.policy import default

from odoo import api, fields, models
class ResPartner(models.Model):
    _inherit = 'res.partner'

    purchase_id=fields.One2many("purchase.order","partner_id",string="purchase")




    def action_get_purchase_order(self):
        """To create smart button transfer """
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Purchases',
            'view_mode': 'list,form',
            'res_model': 'purchase.order',
            'domain': [('partner_id', '=', self.id)],
            'context': "{'create': False}"
        }
