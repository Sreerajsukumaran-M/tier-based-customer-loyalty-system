# -*- coding: utf-8 -*-

from odoo import  models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_add_discount(self):
        discount = self.partner_id.loyalty_discount
        print(discount)

        for rec in self.order_line:
            rec.write({'discount': discount})
