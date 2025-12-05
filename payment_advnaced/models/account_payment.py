# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import  models, fields, api


class AccountPayment(models.Model):
    _inherit = "account.payment"

    account_move_ids = fields.Many2many("account.move",string="Account Moves",compute="_compute_invoice_ids")
    account_custom_ids = fields.Many2many(
        "account.move",
        "account_payment_move_rel",
        string="Account Moves",
        domain="[('id', 'in', account_move_ids)]",
    )

    @api.depends('payment_type','partner_id')
    def _compute_invoice_ids(self):
        for rec in self:
            domain=[]
            if rec.payment_type == "inbound":
                domain = [('partner_id','=',rec.partner_id.id),
                    ('move_type', 'in', ['out_invoice', 'out_refund']),
                    ('state', '=', 'posted'),
                    ('payment_state', '!=', 'paid')
                ]
            else:
                domain = [('partner_id','=',rec.partner_id.id),
                    ('move_type', 'in', ['in_invoice', 'in_refund']),
                    ('state', '=', 'posted'),
                    ('payment_state', '!=', 'paid')
                ]

            moves = rec.env['account.move'].search(domain)
            rec.account_move_ids = moves

    def action_post(self):
        res = super().action_post()
        for payment in self:
            pay_ml = payment.move_id.line_ids.filtered(
                lambda l: l.account_id == payment.destination_account_id
            )
            for move in payment.account_custom_ids:

                amount_to_pay = move.value_to_pay
                inv_ml = move.line_ids.filtered(
                    lambda l: l.account_id == payment.destination_account_id
                )
                debit_line = inv_ml if inv_ml.debit > 0 else pay_ml
                credit_line = pay_ml if pay_ml.credit > 0 else inv_ml
                amount_currency = amount_to_pay
                self.env["account.partial.reconcile"].create({
                    "debit_move_id": debit_line.id,
                    "credit_move_id": credit_line.id,
                    "amount": amount_to_pay,
                    "debit_amount_currency": amount_to_pay if debit_line.currency_id else 0.0,
                    "credit_amount_currency": amount_currency if credit_line.currency_id else 0.0,
                })

        self.action_validate()

        return res