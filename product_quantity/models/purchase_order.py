# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields,api


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'


    purchase_order_line_ids = fields.One2many("purchase.order.line",
                                              string="Purchase Lines",compute="compute_existing_lines")
    def compute_existing_lines(self):
        for record in self:
            lines= self.env['purchase.order.line'].search([('order_id.partner_id','=',self.partner_id.id),
                                                           ('order_id.state','=','purchase')],
                                                          order='create_date desc',limit=20)
            print(lines)
            record.purchase_order_line_ids = lines
    def action_add_purchase_all(self):
        print("ll")
        for record in self.purchase_order_line_ids:
            new_line=self.env['purchase.order.line'].create({
                'product_id': record.product_id.id,
                'product_qty':record.product_qty,
                'price_unit' : record.price_unit,
                'order_id'  : self.id
            })








