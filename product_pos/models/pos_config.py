# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import models,fields
class PosConfig(models.Model):
    _inherit = 'pos.config'

    enable_rating = fields.Boolean(string="Rating")
