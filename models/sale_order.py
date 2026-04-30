from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_add_discount(self):
        discount = self.partner_id.loyalty_discount
        print(discount)

        draft_count = self.env['sale.order.line'].search(
            [('order_id.partner_id', '=', self.partner_id), ('order_id.state', '=', 'draft')])

        for i in draft_count:
            i.write({'discount': discount})
