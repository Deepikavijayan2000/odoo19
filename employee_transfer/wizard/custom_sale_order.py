# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models
from odoo.exceptions import ValidationError


class CustomSaleOrder(models.TransientModel):
    _name = 'custom.sale.order'
    _description = "Custom Sale Order"

    customer_id = fields.Many2one("res.partner",
                                  string="Customer")
    sale_order_ids = fields.Many2many(
        'sale.order.line',
        default=lambda self: self.env.context.get('active_ids'))

    def action_create_custom_sale_order(self):
        print('self orderlines', self.sale_order_ids.product_id)
        sale_order = self.env['sale.order'].create({
            'partner_id': self.customer_id.id,
            'order_line': [
                fields.Command.create({
                    'product_id': rec.product_id.id,

                })for rec in self.sale_order_ids
            ]
        })
        return sale_order
