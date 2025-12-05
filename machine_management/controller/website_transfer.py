from odoo import http
from odoo.http import request
class WebFormController(http.Controller):
   @http.route('/transfer', auth='public', website=True)
   def display_web_form(self, **kwargs):
       transfers = request.env['machine.transfer'].search([])

       return request.render('machine_management.transfer_list_webisite_template',{
           'transfers': transfers,
       })