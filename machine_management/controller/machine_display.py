from odoo import http
from odoo.http import request

class MachineDetailsController(http.Controller):

    @http.route('/machine/<int:machine_id>', type='http', auth='public', website=True)
    def machine_detail(self, machine_id, **kwargs):
        machine = request.env['machine.management'].sudo().browse(machine_id)
        return request.render('machine_management.machine_detail_template', {
            'machine': machine,
        })
