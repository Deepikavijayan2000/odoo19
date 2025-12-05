from odoo import  api, fields, models
# from odoo.tools import groupby, OrderedSet


class AccountMove(models.Model):
    _name = 'account.move'
    _inherit = 'account.move'

    service_id = fields.Many2one("machine.service",
                                  "Service")


