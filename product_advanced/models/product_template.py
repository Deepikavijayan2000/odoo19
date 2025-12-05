# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields,models,api
class ProductTemplate(models.Model):
    _inherit = 'product.template'

    product_brand_id=fields.Many2one("product.brand",
                                     string="Product Brand")
    product_master_type=fields.Selection([
                                          ('single_product','Single Product'),
                                          ('branded_product','Branded Product')],
                                         string="Master Product Type",default="branded_product")
    average_cost_product = fields.Float(string='Average cost',compute="compute_average_cost")
    # product_rating=fields.Selection([('5','5'),('4','4'),('3','3'),('2','2'),('1','1')],string="Rating")



    def compute_average_cost(self):
        """To calculate the average cost"""
        for record in self:
            if record.product_variant_ids:
                purchase_orders = self.env['purchase.order.line'].search(
                    [('product_template_id', '=', record.id)]).mapped('price_unit')
                print(purchase_orders)
                if purchase_orders:
                    record.average_cost_product = sum(purchase_orders) / len(
                        purchase_orders)
                else:
                    record.average_cost_product = 0.0












