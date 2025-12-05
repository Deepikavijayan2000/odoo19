# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models
from odoo.exceptions import ValidationError
import io
import json
import xlsxwriter
from odoo.tools import json_default


class MachineTransferReport(models.TransientModel):

   _name = 'machine.transfer.report'
   _description = "Transfer Report"

   customer_ids =fields.Many2many("res.partner",
                                  "partner_id",
                                  string="Customer")
   machine_ids = fields.Many2many("machine.management",
                                  "name",
                                  string="Machine")

   from_date = fields.Date(string="From Date")
   to_date = fields.Date(string="To Date")
   transfer_type=fields.Selection([('install','Install'),
                                    ('remove','Remove')],
                                   string="Types")
   def get_report_data(self):

       query = """SELECT 
                             rp.name AS customer_name, 
                             mm.name AS machine_name,
                             mt.transfer_type,
                            to_char((mt.transfer_date),'DD/MM/YYYY') as transfer_date
                             FROM machine_transfer AS mt
                             LEFT JOIN res_partner AS rp ON rp.id = mt.customer_id
                             JOIN machine_management AS mm ON mm.id = mt.machine_id
                            """
       params = []
       if self.customer_ids:
           query += """ WHERE mt.customer_id IN %s"""
           params.append(tuple(
               self.customer_ids.ids))

       if self.machine_ids:
           query += """ 
                       AND mt.machine_id IN %s"""
           params.append(
               tuple(
                   self.machine_ids.ids))
       if self.from_date:
           query += """ 
                       AND mt.transfer_date >= %s"""
           params.append(self.from_date
                              )
       if self.to_date:
           query += """ 
                          AND mt.transfer_date <= %s"""
           params.append(self.to_date
                              )

       if self.transfer_type:
           query += """ AND mt.transfer_type = %s"""
           params.append(
               self.transfer_type)

       if (self.from_date and self.to_date) and (
               self.to_date <= self.from_date):
           raise ValidationError("The end date must be after start date")

       self.env.cr.execute(query, tuple(params))
       report = self.env.cr.dictfetchall()
       customer = list([rec['customer_name'] for rec in report])
       customer_same = len(set(customer))
       if not report:
           raise ValidationError("No data Available")

       return report


   def action_create_machinepdf(self):
        """To collect the data from db to reports"""
        report = self.get_report_data()
        customers = list([rec['customer_name'] for rec in report])
        customer_same = len(set(customers))
        machines=list([rec['machine_name'] for rec in report])
        machines_same = len(set(machines))
        for rec in report:
                 rec['transfer_type'] = rec['transfer_type'].title()
        report_length=len(report)

        data = {'date': self.read()[0],
                'report': report,
                'customer_same': customer_same,
                'machines_same': machines_same,
                'report_length': report_length
                }
        return self.env.ref(
               'machine_management.action_report_machine_transfer_widget_form').report_action(None,
                                                       data=data)

   def action_create_machinexlsx(self):
       """To create xlsx report """
       report = self.get_report_data()
       customer_same = len(set(list([rec['customer_name'] for rec in report])))
       machines_same = len(set(list([rec['machine_name'] for rec in report])))
       report_length = len(report)
       data = {
                       'report':report,
                       'customer_same' : customer_same,
                       'machines_same': machines_same,
                       'report_length' : report_length
                   }
       return {
                       'type': 'ir.actions.report',
                       'data': {'model': 'machine.transfer.report',
                                'options': json.dumps(data,
                                                      default=json_default),
                                'output_format': 'xlsx',
                                'report_name': 'Machine transfer Excel Report',
                                },
                       'report_type': 'xlsx',
                   }

   def get_xlsx_report(self, data, response):
               """To get the Excel report """
               output = io.BytesIO()
               workbook = xlsxwriter.Workbook(output, {'in_memory': True})
               sheet = workbook.add_worksheet()
               cell_format = workbook.add_format(
                   {'font_size': '12px', 'align': 'center', 'bold': True})
               cell_format.set_border(1)
               head = workbook.add_format(
                   {'align': 'center', 'bold': True,
                    'font_size': '20px',
                    'font_color': '#9C0006',
                    'valign' : 'vcenter'})
               head.set_border(1)
               subhead=workbook.add_format({'align': 'center', 'bold': True,
                    'font_size': '15px',
                    'font_color': 'Blue',
                    'valign' : 'vcenter'
               })

               txt = workbook.add_format(
                   {'font_size': '10px', 'align': 'center',})
               sheet.merge_range('A1:Q3', 'EXCEL REPORT', head)

               installs = [rec for rec in data['report'] if
                           rec['transfer_type'] == 'install']
               removes = [rec for rec in data['report'] if
                          rec['transfer_type'] == 'remove']

               # Install records
               if len(installs) >=1:
                   sheet.merge_range('A5:I6', 'Installable', subhead)
                   customer = list([rec['customer_name'].title() for rec in installs])
                   machines = list([rec['machine_name'].title() for rec in installs])
                   transfer_type = list(
                       [rec['transfer_type'].title() for rec in installs])
                   transfer_date = list([rec['transfer_date'] for rec in installs])

                   if data['customer_same'] != 1 or data['report_length'] == 1 :
                       sheet.merge_range('A8:B8', 'Customer', cell_format)

                       for i, customer in enumerate(customer,
                                               start=10):
                            sheet.merge_range(f'A{i}:B{i}', customer, txt)
                   else:
                       sheet.merge_range('A4:B4', 'Customer:', cell_format)
                       sheet.merge_range('C4:D4', data['report'][0]['customer_name'], txt)
                   if data['machines_same'] != 1 or data['report_length'] == 1:

                       sheet.merge_range('C8:D8', 'Machines', cell_format)
                       for i, machine in enumerate(machines,
                                                    start=10):
                           sheet.merge_range(f'C{i}:D{i}', machine, txt)
                   else:
                       sheet.merge_range('F4:G4', 'Machine:', cell_format)
                       sheet.merge_range('H4:I4',
                                         data['report'][0]['machine_name'], txt)

                   sheet.merge_range('E8:F8', 'Types', cell_format)
                   for i, type in enumerate(transfer_type,
                                               start=10):
                       sheet.merge_range(f'E{i}:F{i}', type, txt)

                   sheet.merge_range('G8:H8', 'Transfer Date', cell_format)
                   for i, date in enumerate(transfer_date,
                                            start=10):
                       sheet.merge_range(f'G{i}:H{i}', date, txt)


               # Removable records
               if len(removes) >=1:
                   sheet.merge_range('J5:Q6', 'Removable', subhead)
                   machines_remove = list([rec['machine_name'].title() for rec in removes])
                   transfer_type_remove = list(
                       [rec['transfer_type'].title() for rec in removes])
                   transfer_date_remove = list([rec['transfer_date'] for rec in removes])

                   if data['machines_same'] != 1 or data['report_length'] == 1:

                       sheet.merge_range('K8:L8', 'Machines', cell_format)
                       for i, machine in enumerate(machines_remove,
                                                   start=10):
                           sheet.merge_range(f'K{i}:L{i}', machine, txt)
                   else:
                       sheet.merge_range('F4:G4', 'Machine:', cell_format)
                       sheet.merge_range('H4:I4',
                                         data['report'][0]['machine_name'], txt)
                   sheet.merge_range('M8:N8', 'Types', cell_format)
                   for i, type in enumerate(transfer_type_remove,
                                            start=10):
                       sheet.merge_range(f'M{i}:N{i}', type, txt)

                   sheet.merge_range('O8:P8', 'Transfer Date', cell_format)
                   for i, date in enumerate(transfer_date_remove,
                                            start=10):
                       sheet.merge_range(f'O{i}:P{i}', date, txt)

               workbook.close()
               output.seek(0)
               response.stream.write(output.read())
               output.close()



