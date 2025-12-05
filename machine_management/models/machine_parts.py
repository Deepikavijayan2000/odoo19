# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields,models
class MachineProduct(models.Model):
    _name = "machine.parts"
    _description = "Machine Parts"


    machine_parts_id=fields.Many2one("machine.management",
                                     "machine")
    machine_service_id=fields.Many2one("machine.service",
                                       "machine_service")
    product_id = fields.Many2one(
        comodel_name='product.product',
        string="Product",
        )
    quantity= fields.Integer(string="Quantity",
                            default=1.0,
                            required=True)
    product_uom_id = fields.Many2one("uom.uom",
                                     string="Unit")
    currency_id = fields.Many2one('res.currency',
                                  string="Currency",
                                  default=lambda
                                      self: self.env.user.company_id.currency_id.id)
    unit_price=fields.Monetary(string="Unit Price",
                               required=True)





