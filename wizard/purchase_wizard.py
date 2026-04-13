
from odoo import models, fields


class PurchaseWizard(models.TransientModel):
    _name = 'purchase.wizard'
    _description = 'Wizard to Create  RFQ'

    product_id = fields.Many2one('product.template', string="Product", required=True)
    quantity = fields.Float(string="Quantity", default=1.0, required=True)
    standard_price = fields.Float(string="Cost",related='product_id.standard_price')
    currency_id = fields.Many2one('res.currency', string="Currency")

    def action_confirm(self):
        """This function will create rfq for the product with vendor at top of the list,if rfq for same vendor
        exists then add the product to rfq else create  new rfq for the product"""
        self.ensure_one()
        seller = self.product_id.seller_ids and self.product_id.seller_ids[0]
        vendor = seller.partner_id
        rfq = self.env['purchase.order'].search([
            ('partner_id', '=', vendor.id),
            ('state', '=', 'draft'),
        ], limit=1)
        if rfq:
            line = rfq.order_line.filtered(lambda l: l.product_id.id == self.product_id.id)
            if line:
                line.write({'product_qty': line.product_qty + self.quantity, 'price_unit': self.standard_price })

            else:
                self.env['purchase.order.line'].create({
                    'order_id': rfq.id,
                    'product_id': self.product_id.id,
                    'product_qty': self.quantity,
                    'price_unit': self.standard_price,
                })
        else:
            rfq = self.env['purchase.order'].create({
                'partner_id': vendor.id,
                'order_line': [(0, 0, {
                    'product_id': self.product_id.id,
                    'product_qty': self.quantity,
                    'price_unit': self.standard_price,
                })]
            })

        rfq.button_confirm()
