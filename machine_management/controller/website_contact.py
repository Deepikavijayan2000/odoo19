from odoo import http
from odoo.http import request
class WebFormController(http.Controller):
   @http.route('/contacts', auth='public', website=True)
   def display_web_form(self, **kwargs):

       return request.render('machine_management.web_contact_form_template')

   @http.route('/contact/submit', type='http', auth='public', website=True, methods=['POST'])
   def handle_web_form_submission(self, **post):
       print("iii")
       request.env['res.partner'].sudo().create({
           'name': post.get('name'),
           'phone': post.get('phone'),
           'email': post.get('email'),
       })
       return request.redirect('/contactus-thank-you')