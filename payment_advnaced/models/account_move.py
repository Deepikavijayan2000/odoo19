# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
#
# from odoo import models,fields,api
#
# class AccountMove(models.Model):
#     _inherit = 'account.move'
#
#     # value_to_pay = fields.Float("Pay")
#     # value_balance = fields.Float("Balance" , compute="_compute_balance")
#     #
#     # def _compute_balance(self):
#     #     print('pp')
#     #     for rec in self:
#     #        rec.value_balance = rec.amount_total_in_currency_signed - rec.value_to_pay

from odoo import models, fields, api
from odoo.exceptions import UserError

class AccountMove(models.Model):
        _inherit = 'account.move'

        delivery_picking_ids = fields.Many2many('stock.picking',
            compute="_compute_delivery_pickings",
            string="Deliveries"
        )
        delivery_count = fields.Integer("Delivery Count",
                                        compute="_compute_delivery_pickings")

        return_picking_ids = fields.One2many('stock.picking',
            'invoice_orign_id',
            string='Return Pickings',
            copy=False
        )
        return_picking_count = fields.Integer(string="Return Picking Count",
            compute='_compute_return_picking_count',
            store=True
        )

        @api.depends('invoice_line_ids')
        def _compute_delivery_pickings(self):
            for move in self:
                pickings = self.env['stock.picking'].search([
                    ('origin', '=', move.name),
                    ('picking_type_id.code', '=', 'outgoing')
                ])
                move.delivery_picking_ids = pickings
                move.delivery_count = len(pickings)

        @api.depends('return_picking_ids')
        def _compute_return_picking_count(self):
            for move in self:
                move.return_picking_count = len(move.return_picking_ids)

        def _create_deliver_from_invoice(self):
            self.ensure_one()

            picking_vals = {
                'partner_id': self.partner_id.id,
                'picking_type_id': self.env.ref('stock.picking_type_out').id,
                'location_id': self.env.ref('stock.stock_location_stock').id,
                'location_dest_id': self.partner_id.property_stock_customer.id,
                'origin': self.name,
                'move_type': 'direct',
            }

            picking = self.env['stock.picking'].create(picking_vals)

            self.write({
                'delivery_picking_ids': [fields.Command.link(picking.id)]
            })

            StockMove = self.env['stock.move']
            for line in self.invoice_line_ids:
                StockMove.create({
                    'product_id': line.product_id.id,
                    'product_uom_qty': line.quantity,
                    'product_uom': line.product_uom_id.id,
                    'picking_id': picking.id,
                    'location_id': self.env.ref('stock.stock_location_stock').id,
                    'location_dest_id': self.partner_id.property_stock_customer.id,
                })

            picking.action_confirm()
            picking.action_assign()
            return picking

        def action_view_delivery_invoice(self):
            self.ensure_one()
            if len(self.delivery_picking_ids) == 1:
                picking = self.delivery_picking_ids[0]
                return {
                    'type': 'ir.actions.act_window',
                        'name': 'Delivery Order',
                        'view_mode': 'form',
                        'res_model': 'stock.picking',
                        'res_id': picking.id,
                        'target': 'current',
                    }
            return {
                'type': 'ir.actions.act_window',
                    'name': 'Delivery Orders',
                    'view_mode': 'tree,form',
                    'res_model': 'stock.picking',
                    'domain': [('id', 'in', self.delivery_picking_ids.ids)],
                    'target': 'current',
                }

        def _create_return_from_creditnote(self):
            self.ensure_one()

            original_pick = self.reversed_entry_id.delivery_picking_ids[:1]
            if original_pick.state != 'done':
                raise UserError("Delivery not validated")
            return_wizard = self.env['stock.return.picking'].create({
                'picking_id': original_pick.id,
                'product_return_moves': [
                    fields.Command.create({
                        'product_id': line.product_id.id,
                        'quantity': line.quantity,
                    }) for line in self.invoice_line_ids
                ]
            })

            return_vals = return_wizard.action_create_returns()
            return_picking = self.env['stock.picking'].browse(
                return_vals.get('res_id'))

            return_picking.write({'invoice_orign_id': self.id})
            self.write({'return_picking_ids': [
                fields.Command.link(return_picking.id)]})

            return_picking.write({'move_type': 'direct'})
            return_picking.action_confirm()
            return_picking.action_assign()

            return return_picking

        def action_view_return_pickings(self):
            self.ensure_one()
            if len(self.return_picking_ids) == 1:
                picking = self.return_picking_ids[0]
                return {
                    'type': 'ir.actions.act_window',
                    'name': 'Return Picking',
                    'view_mode': 'form',
                    'res_model': 'stock.picking',
                    'res_id': picking.id,
                    'target': 'current',
                }

            return {
                'type': 'ir.actions.act_window',
                'name': 'Return Pickings',
                'view_mode': 'tree,form',
                'res_model': 'stock.picking',
                'domain': [('id', 'in', self.return_picking_ids.ids)],
                'target': 'current',
            }

        def action_post(self):
            res = super().action_post()
            for move in self:
                if move.move_type == 'out_invoice':
                    move._create_deliver_from_invoice()
                if move.move_type == 'out_refund':
                    move._create_return_from_creditnote()
            return res