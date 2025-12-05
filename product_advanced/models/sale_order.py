# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields,api
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = "sale.order"

    is_prime_customer=fields.Boolean(string="Is Prime Customer", related="partner_id.is_prime_customer")


    @api.onchange('order_line')
    def check_master_type(self):
        """To change brand """

        for record in self.order_line:
            print(record.product_id.product_master_type)
            if record.product_id.product_master_type == 'single_product':
                record.is_master_type = True
            else:
                record.is_master_type = False

            print(record.is_master_type)

