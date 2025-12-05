# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.


from odoo import models,fields,api
from odoo.exceptions import ValidationError
from datetime import timedelta


class ProductQuantity(models.Model):
    _name ="product.quantity"
    _description = "Product Quantity"
    _rec_name = "product_id"

    product_id = fields.Many2one("product.product","Product")
    location_id =fields.Many2one("stock.location","Location")
    on_hand_qty = fields.Integer(string="On Hand Quantity",
                                 compute="_compute_on_hand_quantity",store=True)

    @api.depends('product_id','location_id')
    def _compute_on_hand_quantity(self):
        print("kk")
        quant = self.env['stock.quant']
        quatity = self.product_id._compute_quantities_dict(
            self.env.context.get('lot_id'), self.env.context.get('owner_id'),
            self.env.context.get('package_id'),
            self.env.context.get('from_date'), self.env.context.get('to_date'))

        self.on_hand_qty = quant._get_available_quantity(self.product_id, self.location_id)





