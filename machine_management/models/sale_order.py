# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = "sale.order"


    def action_validate_sale_order(self):
        # print(self.env['sale.order'].search([]).filtered(lambda l:l.state == 'draft').mapped('order_line').filtered(lambda l: l.product_uom_qty > 30))
        # order_lines = self.env['sale.order'].search([]).mapped('order_line').filtered(lambda l: l.product_uom_qty > 30)
        order_lines=(self.env['sale.order'].search([]).
                     filtered(lambda l:l.state == 'draft').
                     mapped('order_line').
                     filtered(lambda l: l.product_uom_qty > 30))

        print(order_lines)

        if order_lines:
                self.action_confirm()

    