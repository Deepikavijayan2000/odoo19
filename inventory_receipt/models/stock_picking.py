# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models,api

class StockPickingType(models.Model):
    _inherit = 'stock.picking'


    @api.onchange('move_ids')
    def change_default_location(self):
        res= self.move_ids.filtered(lambda l:l.product_id.weight > 50)
        print(res)
        if res:
            heavy_rack_location = self.env.ref(
                "inventory_receipt.heavy_rack_location")
            self.location_dest_id = heavy_rack_location

            # res.location_dest_id = heavy_rack_location

        # for rec in self.move_ids:
        #     if rec.product_id.weight > 50:
        #         print("hhh")
        #         heavy_rack_location = self.env.ref(
        #             "inventory_receipt.heavy_rack_location")
        #         print(heavy_rack_location)
        #         self.location_dest_id = heavy_rack_location

