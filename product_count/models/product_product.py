# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields,models,api
class ProductProduct(models.Model):
    _inherit = 'product.product'


    to_quantity = fields.Integer(string="Quantity")
    sales_count =fields.Integer(string="Sale Order count",
                                compute="_compute_sale_order_count",store=True)
    purchase_count = fields.Integer(string="Purchase Order count",
                                compute="_compute_purchase_order_count",store=True)
    purchase_order_count = fields.Integer("Purchase Order",compute="_get_purchase_count")
    sales_order_count = fields.Integer("Sale Order",compute="_get_sale_count")
    customer_id = fields.Many2one("res.partner","Customer")
    tax_ids = fields.Many2many("account.tax",string="Tax")

    @api.depends('to_quantity','customer_id')
    def _compute_sale_order_count(self):
        for record in self:
            record.sales_count =self.env['sale.order'].search_count([('order_line.product_id.id', '=', self.id),
                                                                     ('order_line.product_uom_qty', '=', record.to_quantity),
                                                                     ('partner_id','=',self.customer_id),
                                                                     ('order_line.tax_ids','in',record.tax_ids)])
            # sales = self.env['sale.order'].search([('partner_id','=',self.customer_id)]).mapped('order_line').filtered(lambda l:l.product_id.id == self.id and l.product_uom_qty == record.to_quantity).order_id
            # print(sales)
            sales = self.env['sale.order'].search( [('partner_id', '=', self.customer_id)])
            order_line = sales.mapped('order_line')
            print(order_line)
            filtererd_orderline=order_line.filtered(lambda l:l.product_id.id == self.id and l.product_uom_qty == record.to_quantity)
            print("filtererd_orderline", filtererd_orderline)
            order = filtererd_orderline.mapped('order_id')
            print(order)
            print(len(order))

    @api.depends('to_quantity','customer_id')
    def _compute_purchase_order_count(self):
        for record in self:
            record.purchase_count = self.env['purchase.order'].search_count([('order_line.product_id.id', '=', record.id),
                                                                             ('order_line.product_qty', '=', record.to_quantity),
                                                                              ('partner_id','=',self.customer_id),
                                                                             ('order_line.tax_ids','in',record.tax_ids)])
    def action_get_sales_count(self):
        print("kk")
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'SaleOrder',
            'view_mode': 'list,form',
            'res_model': 'sale.order',
            'domain': [('order_line.product_id.id', '=', self.id)],
            'context': "{'create': False}"
        }
    def _get_sale_count(self):
        """To calculate count of purchase"""
        for record in self:
            record.sales_order_count = self.env['sale.order'].search_count(
                [('order_line.product_id.id', '=', self.id)])

    def action_get_purchase_count(self):
        print("ppp")
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Purchase Order',
            'view_mode': 'list,form',
            'res_model': 'purchase.order',
            'domain': [('order_line.product_id.id', '=', self.id)],
            'context': "{'create': False}"
        }

    def _get_purchase_count(self):
        """To calculate count of purchase"""
        for record in self:
            record.purchase_order_count = self.env['purchase.order'].search_count(
                [('order_line.product_id.id', '=', record.id)])