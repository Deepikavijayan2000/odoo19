# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields,models,api
class ProductProduct(models.Model):
    _inherit = 'product.product'

    average_cost_product = fields.Float(string='Average cost',
                                compute="compute_average_cost")

    def compute_average_cost(self):
        """To calculate the average cost"""
        for record in self:
            purchase_orders = self.env['purchase.order.line'].search(
                [('product_id', '=', record.id)]).mapped('price_unit')
            if purchase_orders:
                record.average_cost_product = sum(purchase_orders)/len(purchase_orders)
            else:
                record.average_cost_product = 0.0