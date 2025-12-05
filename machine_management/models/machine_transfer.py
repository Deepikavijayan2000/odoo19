# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.


from odoo import fields, models,api
class MachineTransfer(models.Model):
    _name = "machine.transfer"
    _description = "Machine_Transfers"
    _rec_name = "transfer_date"



    transfer_date=fields.Date(string="Transfer Date",required=True)

    machine_id=fields.Many2one("machine.management",
                                 string="Machines", required=True,
                               domain="[('id', 'in', machine_ids)]")

    serial_number = fields.Char(string="Serial_number",
                                related="machine_id.serial_number")
    transfer_type=fields.Selection([('install','Install'),
                                    ('remove','Remove')],
                                   string="Types")
    customer_id=fields.Many2one("res.partner",
                                "Customer")
    internal_notes=fields.Text(string="Internal Notes")
    state=fields.Selection([('draft','Draft'),('confirm','Confirm')]
                           ,default="draft")
    machine_ids=fields.Many2many("machine.management",
                                  string="Transfer Id")
    active=fields.Boolean(string="Active", default=True)
    company_id = fields.Many2one(
        comodel_name='res.company',
        required=True, index=True,
        default=lambda self: self.env.company)



    def transfer(self):
        """To update the fields"""
        self.write({'state' : 'confirm'
                    })
        self.machine_id.write({'state' : 'in_service',
                              'customer_id' : self.customer_id})


    @api.onchange('transfer_type')
    def _get_model_state(self):
        """To change the domain of machines"""
        domain = []
        if  self.transfer_type=='install':
                domain= [('state', '=', 'active')]

        elif self.transfer_type == 'remove':

                domain=[('state', '=', 'in_service')]

        self.update({
            'machine_ids': [
                (fields.Command.set(self.machine_id.search(domain).ids))]
        })
        print(self.machine_ids)


    def action_preview_machine_transfer(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'target': 'new',
            'url': '/odoo/transfers/%s' %self.id,
        }













