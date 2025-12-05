# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields,models,api
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = "sale.order.line"

    product_brand_id = fields.Many2one("product.brand",
                                       string="Product Brand",
                                       related="product_id.product_brand_id",
                                       )
    is_master_type = fields.Boolean("Master",compute="change_master_type")

    @api.depends('product_id')
    def change_master_type(self):
        """To change the vlue of brand"""

        for record in self:
            print(record.product_id.product_master_type)

            if record.product_id.product_master_type == 'single_product':
                record.is_master_type = True
            else:
                record.is_master_type = False

            print(record.is_master_type)



