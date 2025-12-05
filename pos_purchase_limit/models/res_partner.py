# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from email.policy import default

from odoo import api, fields, models
class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_active_purchase_limit=fields.Boolean(string="Active Purchase Limit")
    purchase_limit = fields.Float(string="Purchase Limit")
    def _load_pos_data_fields(self, config):
        params = super()._load_pos_data_fields(config)
        params += ['is_active_purchase_limit','purchase_limit']
        print(params)
        print(super())
        return params

