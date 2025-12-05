# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from collections import defaultdict
from odoo import models,fields
from odoo.exceptions import UserError

class AccountPayment(models.Model):
    _inherit = 'account.payment'

    def _prepare_move_line_default_vals(self, write_off_line_vals=None,
                                        force_balance=None):
        print("_prepare_move_line_default_vals inherit")
        res = super()._prepare_move_line_default_vals(write_off_line_vals=write_off_line_vals,
                                                      force_balance=force_balance)
        pos_method = self.pos_payment_method_id
        print("pos_methd1",pos_method)
        fee_amount = pos_method.bank_fees
        fee_account = pos_method.bank_fees_account_id
        print("fee",fee_amount)

        if not (fee_amount and fee_account):
            return res
        liquidity_line = next(
            (line for line in res if
             line.get("account_id") == self.destination_account_id.id),
            None
        )
        if res[0]['debit'] > 0:
            res[0]['amount_currency'] -= fee_amount
        else:
            liquidity_line['credit'] -= fee_amount

        fee_line = {
        'name': 'Bank Fee',
        'date_maturity': self.date,
        'amount_currency': -fee_amount if liquidity_line[
                                              'debit'] > 0 else fee_amount,
        'currency_id': self.currency_id.id,
        'debit': fee_amount if liquidity_line['debit'] < 0 else 0.0,
        'credit': fee_amount if liquidity_line['debit'] > 0 else 0.0,
        'partner_id': self.partner_id.id,
        'account_id': fee_account.id,
    }
        res.append(fee_line)
        print("res",res)

        return res

