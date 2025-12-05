# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import models,fields,api
from odoo.exceptions import UserError

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    def button_confirm(self):
        order_lines = self.order_line.filtered(lambda l:l.product_template_id.average_cost_product < 100)
        rest_order = self.order_line - order_lines
        print(order_lines)
        print(rest_order)
        if rest_order:
            purchase_order = self.env['purchase.order'].create({
                'partner_id': self.partner_id.id,
                'order_line': [fields.Command.create({
                    'product_id': rec.product_id.id,
                    'product_qty': rec.product_qty,
                    'price_unit': rec.price_unit,
                    'product_uom_id': rec.product_uom_id.id,
                }) for rec in order_lines
                ]
            })
            print("llll", purchase_order)
            purchase_order.button_confirm()
            # for rec in order_lines:
            #     rec.unlink()
            # self.update({
            #     'order_line':
            #         [(fields.Command.unlink(rec.id)) for rec in order_lines]
            # })
            self.update({
                'order_line':
                    [(fields.Command.delete(rec.id)) for rec in order_lines]
            })
        res = super().button_confirm()
        return res





