# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields, models, api
class ResConfigSettings(models.TransientModel):
   _inherit = 'res.config.settings'

   discount_limit=fields.Float(string="Discount Limit")

   @api.model
   def get_values(self):
       res = super(ResConfigSettings, self).get_values()
       icp_sudo = self.env['ir.config_parameter'].sudo()
       discount_limit = icp_sudo.get_param(
           'res.config.settings.discount_limit')
       res.update(
           discount_limit = discount_limit)
       print("get_values", res)
       return res

   def set_values(self):
       """Set the values. The new values are stored in the configuration parameters."""
       res = super(ResConfigSettings, self).set_values()
       self.env['ir.config_parameter'].sudo().set_param(
           'res.config.settings.discount_limit', self.discount_limit)
       print("set_values", res)
       return res