# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import  api, fields, models
# from odoo.exceptions import UserError
# from odoo.tools import float_compare, float_is_zero


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    # machine_parts_ids = fields.Many2many(
    #     'machine.parts',
    #     string='Machine parts lines', readonly=True, copy=False)
