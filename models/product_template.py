# -*- coding: utf-8 -*-

from odoo import  models

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    def action_open_purchase_wizard(self):
        self.ensure_one()
        return {
            'name': 'Purchase Wizard',
            'type': 'ir.actions.act_window',
            'res_model': 'purchase.wizard',
            'view_mode': 'form',
            'context': {
                'default_product_id': self.id,
                'default_list_price': self.standard_price,
            },
            'target': 'new',
        }
