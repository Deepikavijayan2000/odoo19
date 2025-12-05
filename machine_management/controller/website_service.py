from odoo import http,fields
from odoo.http import request
class WebFormController(http.Controller):
   @http.route('/webform', auth='public', website=True)
   def display_web_form(self, **kwargs):
       machines = request.env['machine.management'].search([])
       print(machines)
       customers = request.env['res.partner'].search([])
       print(customers)
       users = request.env['res.users'].search([])
       print(users)
       return request.render('machine_management.web_form_template' ,{
           'machines': machines,
           'customers' : customers,
           'users':users
       })
   @http.route('/webform/submit', type='http', auth='public', website=True, methods=['POST'])
   def handle_web_form_submission(self, **post):
       print("iii")
       request.env['machine.service'].sudo().create({
           'machine_id': post.get('machines'),
           'customer_id': post.get('customers'),
           'techperson_id' : post.get('users'),
           'date': fields.Date.today()
       })
       return request.redirect('/contactus-thank-you')
