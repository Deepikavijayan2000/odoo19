# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields
class MachineTag(models.Model):
    _name = "machine.tags"
    _description = "Tags for machines"

    name=fields.Char(string="Tags", required=True)
    colors = fields.Integer('Color Index', default=0)
