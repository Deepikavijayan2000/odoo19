# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models,api
from odoo.exceptions import ValidationError


class TransferAmount(models.TransientModel):
    _name = 'transfer.amount'
    _description = 'Transfer Amount'# if not self.account_id.account_type.startswith("asset"):
        #     raise ValidationError("only select Asset account")


    account_id = fields.Many2one("account.account","Accounts",domain=([('account_type','ilike','asset')]))
    account_move_id = fields.Many2one("account.move","Account Move")

    # @api.onchange('account_id')
    # def _onchange_account_id(self):
    #     if not self.account_id.account_type.startswith("asset"):
    #         raise ValidationError("only select Asset account")

    def action_transfer_amount(self):
        """To transfer amount to selected account"""
        reflected_account = False
        best_score = -1
        for line in self.account_move_id.line_ids:
            account_types = line.account_id.account_type
            print("debit",line.debit)
            print("credit",line.credit)
            if account_types.startswith("asset"):
                mult = 1
            elif account_types.startswith("expense"):
                mult = 1
            elif account_types.startswith("liability"):
                mult = -1
            elif account_types.startswith("income"):
                mult = -1
            elif account_types.startswith("equity"):
                mult = -1
            else:
                mult = 0
            effective = mult * line.debit
            print('effective',effective)
            if effective > best_score:
                best_score = effective
                print("best",best_score)
                reflected_account = line.account_id
                print("reflected1", reflected_account.name)
        print("reflected",reflected_account.name)
        journal = self.env['account.journal'].search([('type', '=', 'general')],limit=1)
        move_vals = self.env['account.move'].create({
            'date': fields.Date.today(),
            'journal_id': journal.id,
            'line_ids': [(0,0,{
                    'account_id': reflected_account.id,
                    'name': 'Transfer',
                    'credit': self.account_move_id.amount_total,
                    'debit': 0,
                }),
                (0,0,{
                    'account_id': self.account_id.id,
                    'name': 'Transfer',
                    'debit': self.account_move_id.amount_total,
                    'credit': 0,
                }),
            ]
        })
        move_vals.action_post()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'view_mode': 'form',
            'res_id': move_vals.id,
        }



