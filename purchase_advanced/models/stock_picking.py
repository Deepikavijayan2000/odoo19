# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from dataclasses import fields

from odoo import models,api,fields

class StockPickingType(models.Model):
    _inherit = 'stock.picking'

    purchase_id = fields.Many2one("purchase.order","Purchase")

    def button_validate(self):
        res = super().button_validate()
        date_difference = (self.date_done - self.scheduled_date ).days
        print(date_difference)
        if date_difference <= 0:
            self.purchase_id.rating = '5'
        elif date_difference <= 2:
            self.purchase_id.rating = '4'
        elif date_difference <= 5:
            self.purchase_id.rating = '3'
        elif date_difference <= 10:
            self.purchase_id.rating = '2'
        else:
            self.purchase_id.rating = '1'
        return res

