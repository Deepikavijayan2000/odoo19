# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields,models,api
class ProductTemplate(models.Model):
    _inherit = ['pos.load.mixin','product.template']

    product_rating=fields.Selection([('5','5'),('4','4'),('3','3'),('2','2'),('1','1')],
                                    string="Rating",
                                    default='4')
    is_rating=fields.Boolean(string="Is Rating",compute="compute_enable_rating_state")


    def _load_pos_data_fields(self, config):
        params = super()._load_pos_data_fields(config)
        params += ['product_rating','is_rating']
        print(params)
        print(super())
        return params

    def compute_enable_rating_state(self):
        for rec in self:
            rating=self.env['ir.config_parameter'].sudo().get_param('res.config.settings.pos_enable_rating')
            if rating:
                rec.is_rating=True
            else:
                rec.is_rating=False

