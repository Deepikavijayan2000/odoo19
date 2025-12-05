# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,fields,api
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = "sale.order.line"


    def action_open_wizard(self):
        print('self', self)
        context = self.env.context.copy()
        context['default_sale_order_ids'] = self.ids
        # context = {
        #     'active_model': 'sale.order.line',
        #     'default_active' : active,
        # }
        print(context)
        return {
            'name': ('Create Sale'),
            'res_model': 'custom.sale.order',
            'view_mode': 'form',
            'views': [[False, 'form']],
            'context': context,
            'target': 'new',
            'type': 'ir.actions.act_window',
        }