# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields,api
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = "sale.order"

    is_premium = fields.Boolean(string="Premium",related='partner_id.is_premium')
    custom_value = fields.Integer(string="Custom",related='partner_id.custom_value')

    def action_confirm(self):
            exist_product_list=self.order_line.mapped('product_id')
            print(exist_product_list)
            if len(exist_product_list) < self.custom_value:
                raise ValidationError("The number of order lines must be more or equal")
            return super().action_confirm()




