# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields,models,api
class EmployeeTransfer(models.Model):
    _name='employee.transfer'
    _description='Transfer Request'
    _rec_name = "employee_id"
    _inherit = ['mail.thread','mail.activity.mixin']

    employee_id = fields.Many2one("hr.employee","Employee")
    company_id = fields.Many2one(comodel_name='res.company',
                                 required=True, index=True,
                                 default=lambda self: self.env.company)
    job_id = fields.Many2one("hr.job","Job Position",
                                   related="employee_id.job_id")
    from_company_id = fields.Many2one(comodel_name='res.company',readonly=True
                                 )
    to_company_id = fields.Many2one(comodel_name='res.company',
                                 index=True,
                                    tracking=True)
    state = fields.Selection([('manual','New'),('requested','Requested'),
                              ('approved','Approved')],
                             "State",tracking=True,
                             default="manual")
    internal_notes =fields.Text(string="Internal Notes")
    number = fields.Char('Reference', readonly=True, tracking=True,
                         copy=False, default=lambda self: self.env['ir.sequence'].next_by_code('student.student'))


    def request_transfer(self):
        """A action for button to change the state to requested"""
        self.write({
            'state' : 'requested'
        })

    def validate_transfer(self):
        """A action for button to change the state and to get Company"""
        self.write({
            'state' : 'approved'
        })
        self.employee_id.write({
            'company_id': self.to_company_id
        })
    @api.onchange('employee_id')
    def get_company_name(self):
        """To get the company id of user"""
        print("self", self)
        self.write({
            'from_company_id': self.employee_id.company_id
        })


    @api.model_create_multi
    def create(self, vals_list):
        """ Create a sequence for the employee transfer model """
        for vals in vals_list:
            if vals.get('number', ('New')) == ('New'):
                vals['number'] = (self.env['ir.sequence'].
                                  next_by_code('employee.transfer'))
        return super().create(vals_list)


