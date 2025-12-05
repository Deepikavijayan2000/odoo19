# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from email.policy import default

from odoo import fields, models, api
from odoo.exceptions import ValidationError,UserError


class MachineManagement(models.Model):
    _name = "machine.management"
    _description = "Machine_Management"
    _inherit = ['mail.thread','mail.activity.mixin']

    _unique_serial = models.Constraint(
        'unique(serial_number)',
         'The serial number must be unique')

    name = fields.Char(string="Name", required=True,
                       help="Name of the machine")
    date_of_purchase= fields.Date(string="Purchase Date",
        default=lambda self: fields.Date.today(),
                                  help="Purchase date", tracking=True
    )
    currency_id = fields.Many2one('res.currency',
                                  string="Currency",
                                  default=lambda
                                  self: self.env.user.company_id.currency_id.id)
    purchase_value=fields.Monetary(string="Cost Price",
                                   required=True,
                                   help="The amount of money used to buy")
    customer_id=fields.Many2one("res.partner", "Customer",
                                help="The one who buys machine",
                                tracking=True,
                                readonly = True)
    state=fields.Selection(
        [('active', 'Active'), ('in_service', 'In Service')],
        default='active',string="State", help="Current state")
    image=fields.Binary(string="Image" ,attachment=True)
    description=fields.Text(string="Description",
                            help="Description of the machine")
    active=fields.Boolean(string="Active", default=True)
    is_warranty = fields.Boolean(string="Warranty")
    machine_instructions=fields.Text(string="Machine Instructions")
    company_id = fields.Many2one(
        comodel_name='res.company',
        required=True, index=True,
        default=lambda self: self.env.company)
    serial_number=fields.Char(string="Serial Number", required=True)
    machine_type_id=fields.Many2one("machine.type",
                                 "Machine Types")
    tag_ids=fields.Many2many("machine.tags",string="Tags"
                             )
    machine_parts_ids=fields.One2many("machine.parts",
                                      "machine_parts_id",
                                      string="Machine Parts")
    machine_age=fields.Integer(string="Age",compute="compute_machine_age")
    transfer_count = fields.Integer(string="Transfers",
                                    compute="compute_transfer_count",
                                    default="0")
    service_count = fields.Integer(string="Services",
                                   compute="compute_service_count",
                                   default=0)
    transfer_ids = fields.One2many("machine.transfer",
                                   "machine_id",
                                   "Transfer Ids")
    service_ids= fields.One2many("machine.service",
                                 "machine_id",
                                 "Service id")
    last_service_date = fields.Date(string="Last Service date",
                                    default=lambda self: fields.Date.today(),
                                    required=True)
    service_frequency = fields.Selection(
        [('days', 'Days'), ('weekly', 'Weekly'),
         ('month', 'Month'), ('year', 'Year')],
        "Service Frequency",
        default="days")
    purchase_id =fields.Many2one("purchase.order","Purchases")
    product_id = fields.Many2one('product.product',"Product")
    price =fields.Monetary("Price")
    sale_order_id =fields.Many2one("sale.order.line","Sale")


    #To create sequence

    number = fields.Char('Reference', readonly=True, tracking=True,
                         copy=False, default=lambda self: self.env[
            'ir.sequence'].next_by_code('student.student'))



    @api.model_create_multi
    def create(self, vals_list):
        """ Create a sequence for the machine model """
        for vals in vals_list:
            if vals.get('number', ('New')) == ('New'):
                vals['number'] = (self.env['ir.sequence'].
                                  next_by_code('machine.management'))
        return super().create(vals_list)


    def compute_transfer_count(self):
        """ To compute the count of transfers"""
        for record in self:
            record.transfer_count = self.env['machine.transfer'].search_count(
                [('machine_id', '=', self.id)])

    def action_view_transfer(self):
        """To view the transfers"""
        self.ensure_one()
        return {
                'type': 'ir.actions.act_window',
                'name': 'Transfers',
                'view_mode': 'list,form',
                'res_model': 'machine.transfer',
                'domain': [('machine_id', '=', self.id)],
                'context': "{'create': False}"
            }

    @api.constrains('purchase_value')
    def _check_cost_price(self):
        """To check the cost price of machine """
        if self.purchase_value <= 0:
            raise ValidationError("The cost price must be greater than 0")

    def action_create_transfer(self):
        """To create transfer from machines"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Create Transfer',
            'view_mode': 'form',
            'res_model': 'machine.transfer',
            'context' : { 'default_machine_id' : self.id }
        }
    @api.depends('date_of_purchase')
    def compute_machine_age(self):
        """To calculate the age of machine"""
        for record in self:
            inv_val = fields.Date.today() - record.date_of_purchase
            record.machine_age = inv_val.days

    @api.ondelete(at_uninstall=False)
    def _check_transfer_count(self):
        """To restrict deletion of a machine with transfer"""
        for record in self:
            if record.transfer_count >=  1:
                raise UserError("Machine with a transfer can't be deleted!")

    def action_create_case(self):
        """To create transfer from machines"""
        self.ensure_one()
        if self.state == 'in_service':
            return {
                'type': 'ir.actions.act_window',
                'name': 'Create Case',
                'view_mode': 'form',
                'res_model': 'machine.service',
                'context' : {'default_machine_id' : self.id}
            }

    def action_show_all_cases(self):
        """To show the list of all cases"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'All Case',
            'view_mode': 'list,form',
            'res_model': 'machine.service',
            'context': {'id': self.id}
        }

    def action_confirm_purchase(self):
        """To confirm purchase"""
        if self.purchase_id.state == 'draft':
            self.purchase_id.button_confirm()

        sale_order_line_model = self.env['sale.order'].search([],limit=1)
        price = sale_order_line_model.partner_id.property_product_pricelist._get_product_price(self.product_id, quantity=1.0)
        self.price = price

        # for rec in self.purchase_id.partner_id.property_product_pricelist.item_ids:
        #
        #     if rec.product_tmpl_id :
        #        if rec.product_id:
        #                    if rec.product_id == self.product_id:
        #                        self.write({
        #                                     'price' : rec.fixed_price
        #                                        })

    def compute_service_count(self):
        """ To compute the count of services"""
        for record in self:
            record.service_count = self.env['machine.service'].search_count(
                [('machine_id', '=', self.id)])

    def action_view_service(self):
        """To view the services"""
        self.ensure_one()
        return {
                'type': 'ir.actions.act_window',
                'name': 'Services',
                'view_mode': 'list,form',
                'res_model': 'machine.service',
                'domain': [('machine_id', '=', self.id)],
                'context': "{'create': False}"
            }
    def action_archive(self):
        if self.state == 'active':
            res=super().action_archive()
            service_ids= self.service_ids.search([('state', '=', 'open')])
            print(service_ids)
            self.transfer_ids.write({
                'active' : False
            })
            if service_ids:
                # raise UserError("Service in open state should be to closed state")
                warnings = ({
                    'type': 'ir.actions.client',
                    'tag': 'display_notification',
                    'params': {
                        'title': 'Warning!',
                        'message': f'{self.name}, Changing the state of service to closed .',
                        'type': 'warning',
                        'sticky': False,
                        'next': {'type': 'ir.actions.act_window_close'},

                    }
                })
                self.service_ids.write({
                        'state' : 'cancel'
                })
                self.service_ids.action_archive()
                return warnings
            return res
        else:
            raise UserError("Machine in In service state cnt be archived")

    def action_unarchive(self):
            res = super().action_unarchive()
            transfer_ids = self.transfer_ids.search([('active', '=', False)])
            transfer_ids.action_unarchive()
            service_ids = self.service_ids.search([('active', '=', False)])
            service_ids.action_unarchive()
            return res

    # @api.depends('product_id','sale_order_id.product_uom_id','sale_order_id.product_uom_qty')
    # def _compute_price_unit(self):
    #         self.price=90
    #         sale_order_line_model = self.env['sale.order.line']
    #         res = sale_order_line_model._compute_price_unit()
    #         print(res)
    #         print(sale_order_line_model)
    #         return res










