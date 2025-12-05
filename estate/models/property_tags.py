from odoo import fields, models


class PropertyTagModel(models.Model):
    _name = "property_tag_model"
    _description = "Tags"
    _order = "name"
    _sql_constraints = [
        (
            'unique_property_type',
            'UNIQUE(name)',
            'The property tag must be unique'
        )]
    # _rec_name = "tag"

    name = fields.Char()
    color = fields.Integer('Color Index', default=0)
