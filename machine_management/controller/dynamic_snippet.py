from odoo import http
from odoo.http import request


class WebSnippetController(http.Controller):
   @http.route('/dynamic_machines', type='jsonrpc', auth='public', website=True)
   def display_snippet(self, **kwargs):
       values =[]
       machines = request.env['machine.management'].search([])
       for rec in machines:
           values.append({
               'machines': rec.name,
               'image' : rec.image,
               'id':rec.id
           })
       print("iiii")
       return {'machine' : values}




