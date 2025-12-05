# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.


from odoo import fields,models
class MachineType(models.Model):
    _name="machine.type"
    _description = "Machine types"

    name=fields.Char("Type")