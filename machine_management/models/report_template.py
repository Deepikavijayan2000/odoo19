# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,api

class MachineTransferReport(models.AbstractModel):
    _name = 'report.machine_management.transfer_machine_report'

    @api.model
    def _get_report_values(self, docids, data=None):
        docs = self.env['machine.transfer.report'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'machine.transfer.report',
            'docs': docs,
            'data': data,
        }

