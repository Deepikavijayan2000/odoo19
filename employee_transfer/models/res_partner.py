# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from email.policy import default

from odoo import api, fields, models
class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_premium = fields.Boolean(string="Premium")
    custom_value=fields.Integer(string="Custom")