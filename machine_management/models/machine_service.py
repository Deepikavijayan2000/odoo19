# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from datetime import date

from dateutil.relativedelta import relativedelta

from odoo import fields, models, api
from odoo.exceptions import UserError
from odoo.fields import Command


class MachineService(models.Model):
        _name = "machine.service"
        _description = "Machine Service"
        _inherit = ['mail.thread', 'mail.activity.mixin']
        _rec_name = "machine_id"

        machine_id=fields.Many2one("machine.management",
                                   "Machines", required=True)

        customer_id =fields.Many2one("res.partner",
                                     "Customer", required=True)

        date=fields.Date("Date",tracking=True)

        description=fields.Text(string="Description")

        internal_notes=fields.Text(string="Internal Notes")

        techperson_id=fields.Many2one("res.users",
                                      "Tech Person", required=True,
                                      tracking=True)

        state=fields.Selection([('open','Open'),('started','Started'),
                                ('done','Done'),('cancel','Cancel')],
                               default="open",
                               required=True,
                               tracking=True)

        company_id=fields.Many2one(comodel_name='res.company',
                                    required=True, index=True,
                                    default=lambda self: self.env.company)
        parts_consumed_ids=fields.One2many("machine.parts",
                                           "machine_service_id",
                                           "Parts Consumed"
                                           )
        invoices_count =fields.Integer(string="Invoices",
                                      compute="compute_invoice_count",
                                      default=0)
        invoice_status = fields.Selection(
            [('to_invoice','To Invoice'),('invoiced','Invoiced')],
            string="Invoice Status",
            compute='_compute_invoice_status',
            store=True)
        invoice_id =fields.Many2one("account.move",'Invoices')
        active = fields.Boolean(string="Active",
                                default=True)


        def action_to_open(self):
            self.write({'state': 'started'
                        })
        def action_to_close(self):
            self.write({'state': 'done'
                        })
            template = self.env.ref('machine_management.email_template_name')
            # print(template)
            emails={
                'email_from': self.env.user.email_formatted,
                'email_to'  : self.customer_id.email
            }
            # print(emails)
            template.send_mail(self.id, force_send=True,
                               email_layout_xmlid='mail.mail_notification_light',
                               email_values=emails
                                      )
            for record in self:
                user = self.env.user
                # print(user)
                # print(record.techperson_id.name)
                if record.techperson_id != user and not user.has_group('machine_management.machine_manager_access'):
                    print("hhh")
                    raise UserError("Only techperson and Manager can close the button")




        def action_to_cancel(self):
            self.write({'state': 'cancel'
                        })

        @api.onchange("machine_id")
        def _onchange_machine_id(self):
                """To load the machine parts and customer
                while selecting machine"""
                self.write({
                                'parts_consumed_ids' : [Command.set(self.machine_id.machine_parts_ids.ids)]
                            })


                self.write({'customer_id' : self.machine_id.customer_id.id })

        def _create_invoice(self):

          """To create invoices"""

          service_charge1 = self.env.ref("machine_management.service_charge1")

          invoice = self.env['account.move'].search([
              ('partner_id', '=', self.customer_id.id),
              ('move_type', '=', 'out_invoice'),
              ('state', '=', 'draft'),
          ])
          if not invoice:

              invoice = self.env['account.move'].create({
                        'move_type': 'out_invoice',
                        'partner_id': self.customer_id.id,
                        'service_id': self.id,
                    })

          invoice.write({
              'invoice_line_ids': [Command.create({
                          'product_id': rec.product_id.id,
                          'quantity': rec.quantity,
                          'price_unit': rec.unit_price,
                          'product_uom_id': rec.product_uom_id.id,
                      }) for rec in self.parts_consumed_ids
                  ] })
          service_product_exist= invoice.invoice_line_ids.filtered(
                  lambda l: l.product_id == service_charge1)
          print('hhh')
          print(service_product_exist)
          if not service_product_exist:
              invoice.write({
                  'invoice_line_ids': [Command.create({
                          'product_id' : service_charge1.id,
                          'quantity'   : 1,
                          'price_unit' : 10,
                                  })
                  ]})
          self.write({
              'invoice_id' : invoice.id
          })
          return invoice

        def action_invoice_machines(self):
            """Action button to open created invoices"""

            invoice = self._create_invoice()
            return {
                'type': 'ir.actions.act_window',
                'name': 'Invoices',
                'res_model': 'account.move',
                'view_mode': 'form',
                'res_id': invoice.id,
            }

        def compute_invoice_count(self):
            """ To compute the count of invoices in a service"""
            for record in self:
                record.invoices_count = self.env['account.move'].search_count(
                    [('id', '=', self.invoice_id.id)])
        def action_view_invoice(self):
            """To view the service invoices"""
            self.ensure_one()
            return {
                'type': 'ir.actions.act_window',
                'name': 'Invoices',
                'view_mode': 'list,form',
                'res_model': 'account.move',
                'domain': [('id', '=', self.invoice_id.id)],
                'context': "{'create': False}"
            }
        @api.depends('invoice_id.state')
        def _compute_invoice_status(self):
            """To make the invoice button invisible"""
            if self.invoice_id and self.invoice_id.state == "posted":
                    self.write({
                            'invoice_status' : 'invoiced'
                                })
            else:
                    self.write({
                            'invoice_status': 'to_invoice'
                                })

        @api.model
        def _recurring_services(self):
            machines = self.machine_id.search([('state', '=', 'in_service')])


            print(machines)

            for machine in machines:

                    if machine.service_frequency == 'weekly':
                        next_due_date = machine.last_service_date +relativedelta(weeks=1)

                    elif machine.service_frequency == 'month':
                        next_due_date = machine.last_service_date +relativedelta(days=30)

                    elif machine.service_frequency == 'year':
                        next_due_date = machine.last_service_date +relativedelta(days=365)

                    else:
                        next_due_date = machine.last_service_date +relativedelta(days=1)

                    if next_due_date == date.today():

                        existing_service = machine.service_ids.filtered(
                            lambda s: s.state in ['open', 'started']
                        )
                        print(existing_service)
                        if not existing_service :
                                self.create({
                                'machine_id': machine.id,
                                'customer_id': machine.customer_id.id,
                                'date': fields.Date.today(),
                                'techperson_id': self.env.user.id,
                                'parts_consumed_ids' : machine.machine_parts_ids.ids
                            })

                                machine.write({
                                    'last_service_date' : fields.Date.today()

                                })




