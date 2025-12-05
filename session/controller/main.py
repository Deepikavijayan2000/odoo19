from odoo import http
from odoo.http import request
from markupsafe import Markup
class CustomShop(http.Controller):

    @http.route('/shop/custom', type='http', auth='public', website=True)
    def custom_shop(self, **kwargs):
        products = request.env['product.product'].sudo().search([],limit=12)
        sale = request.env['sale.order'].sudo().search([],limit=1)
        print(sale)
        print(request.params,"params")
        print(request.httprequest,"params")
        print(request.params,"params")



        return request.render('session.custom_shop',{
            'products' : products,
            'page_title' : 'Custom Shop',
            'markup' : ('<span class="bg-success p-2"> Hai Welcome</span>')
        })



