# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields,api
class StockPicking(models.Model):
    _inherit = 'stock.picking'

    invoice_orign_id = fields.Many2one('account.move',string="Invoice_origin")