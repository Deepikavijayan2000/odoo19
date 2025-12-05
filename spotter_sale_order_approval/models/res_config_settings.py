# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields, models, api
class ResConfigSettings(models.TransientModel):
   _inherit = 'res.config.settings'

   approval_limit=fields.Float(string="Approval Limit")
   is_approval = fields.Boolean("Approval")

   @api.model
   def get_values(self):
       res = super(ResConfigSettings, self).get_values()
       icp_sudo = self.env['ir.config_parameter'].sudo()
       is_approval = icp_sudo.get_param(
           'res.config.settings.is_approval')
       res.update(
           is_approval = is_approval)

       approval_limit = icp_sudo.get_param(
           'res.config.settings.approval_limit')
       res.update(
           approval_limit = approval_limit)
       print("get_values", res)
       return res

   def set_values(self):
       """Set the values. The new values are stored in the configuration parameters."""
       res = super(ResConfigSettings, self).set_values()
       self.env['ir.config_parameter'].sudo().set_param(
           'res.config.settings.approval_limit', self.approval_limit)
       self.env['ir.config_parameter'].sudo().set_param(
           'res.config.settings.is_approval', self.is_approval)
       print("set_values", res)
       return res