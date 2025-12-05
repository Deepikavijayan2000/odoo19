# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields,api

class AccountMove(models.Model):
    _inherit = 'account.move'


    def create_quick_sale_order(self):
        print("kk")
        sale = self.env['sale.order'].create({
            'partner_id' : self.partner_id.id,
            'date_order' : self.invoice_date,
            'order_line' : [fields.Command.create({
                'product_id' : rec.product_id.id,
                'qty_delivered' : 1,
            })for rec in self.invoice_line_ids]
        })
        sale.action_confirm()
        print(sale.invoice_ids)
        self.invoice_origin = sale.name
        for rec in  self.invoice_line_ids:
            print(sale.order_line)
            so_line = sale.order_line.filtered(lambda l:l.product_id == rec.product_id )
            print("soline",so_line)
            rec.sale_line_ids = [(6, 0, [so_line.id])]
            sale.invoice_ids = [(4, self.id)]
            print(sale.invoice_ids)

        print(self.id)
        return sale


