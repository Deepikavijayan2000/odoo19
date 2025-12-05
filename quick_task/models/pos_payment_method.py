# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo.exceptions import UserError
from odoo import  models,fields


class PosPaymentMethod(models.Model):
    _inherit = "pos.payment.method"

    bank_fees = fields.Float(string="Bank Fees")
    bank_fees_account_id = fields.Many2one("account.account","Bank fees Account")


