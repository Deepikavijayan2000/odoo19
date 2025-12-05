# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields,api


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order.line'

    def action_add_purchase(self):
        po=self.env.context.get("current_po_id")
        current_purchase = self.browse(po)
        print("ll",current_purchase)

        return current_purchase.create({
                    'product_id': self.product_id.id,
                    'product_qty': self.product_qty,
                    'price_unit': self.price_unit,
                    'order_id': po
                })




