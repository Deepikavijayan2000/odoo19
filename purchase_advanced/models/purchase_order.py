# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from email.policy import default

from dateutil.utils import today

from odoo import models,fields,api
from odoo.exceptions import UserError


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    is_vendor_products = fields.Boolean(string="Vendor Products")
    product_ids=fields.Many2many("product.product",string="Product_lines")
    rating=fields.Selection([('5','5'),('4','4'),('3','3'),
                             ('2','2'),('1','1')],string="Rating")
    stock_data_ids= fields.Many2many("stock.picking","origin")
    average_rating = fields.Integer(string="Average rating")

    @api.onchange('is_vendor_products')
    def get_vendor_products(self):
        domain=[]
        if self.is_vendor_products:
            domain =[('seller_ids.partner_id','=',self.partner_id)]
        self.update({
            'product_ids': [
                (fields.Command.set(self.product_ids.search(domain).ids))]
        })


    def button_confirm(self):
            res = super().button_confirm()
            for record in self:
                if record.partner_id:
                    purchase_orders = self.env['purchase.order'].search([
                        ('partner_id', '=', record.partner_id.id),
                        ('rating', '!=', False)
                    ])
                    length = len(purchase_orders)
                    if length > 1:
                        total_rating = sum(
                            int(rec.rating) for rec in purchase_orders)

                        self.average_rating = total_rating / length
                    else:
                        self.average_rating = 0
            if self.average_rating < 2 :
                raise UserError("cannot be completed ")












