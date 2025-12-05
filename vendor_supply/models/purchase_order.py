# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.


from odoo import models,fields,api
from odoo.exceptions import ValidationError
from datetime import timedelta


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'


    def button_confirm(self):
        cutoff_date = fields.Datetime.now() - timedelta(days=90)
        last_purchase = self.env['purchase.order'].search([
                    ('partner_id', '=', self.partner_id.id),
                    ('state', 'in', ['purchase', 'done']),
                     ('date_approve','>=',cutoff_date)
                ], order='date_approve desc',limit=1)
        if not last_purchase :
                    raise ValidationError("No purchase orders for past 90 days"
                    )
        return super().button_confirm()


