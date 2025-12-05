# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields,models
from odoo.exceptions import ValidationError

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'


    def action_merge_purchase_order(self):
        if len(self.mapped('partner_id')) > 1 :
              raise ValidationError("Please select same customer")
        sale = self.env['purchase.order'].create({
                'partner_id' : self.partner_id.id,
                'order_line' : [
                    fields.Command.create({
                    'product_id' : record.product_id.id,
                    'product_qty' : record.product_qty,
                    'price_unit' : record.price_unit,
                })for record in self.order_line]
            })
        for rec in self:
            rec.button_cancel()
