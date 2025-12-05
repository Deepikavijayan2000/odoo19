# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields, models, api
class ResConfigSettings(models.TransientModel):
   _inherit = 'res.config.settings'

   pos_enable_rating=fields.Boolean(related='pos_config_id.enable_rating',readonly=False)

   @api.model
   def get_values(self):
       res = super(ResConfigSettings, self).get_values()
       icp_sudo = self.env['ir.config_parameter'].sudo()
       pos_enable_rating = icp_sudo.get_param(
           'res.config.settings.pos_enable_rating')
       res.update(
           pos_enable_rating = pos_enable_rating)
       print("get_values", res)
       return res

   def set_values(self):
       """Set the values. The new values are stored in the configuration parameters."""
       res = super(ResConfigSettings, self).set_values()
       self.env['ir.config_parameter'].sudo().set_param(
           'res.config.settings.pos_enable_rating', self.pos_enable_rating)
       print("set_values", res)
       return res