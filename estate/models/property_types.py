from odoo import fields, models


class PropertyModel(models.Model):
    _name = "property_model"
    _description = "Property types"
    _order = "sequence,name"
    _sql_constraints = [
        (
            'unique_property_type',
            'UNIQUE(name)',
            'The property types must be unique'
        )]


    name = fields.Char()
    sequence = fields.Integer('Sequence', default=1, help="Used to order stages. Lower is better.")








