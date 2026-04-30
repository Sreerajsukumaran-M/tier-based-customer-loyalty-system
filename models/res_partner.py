# -*- coding: utf-8 -*-

from odoo import fields, models, api


class ResPartner(models.Model):
    _inherit = 'res.partner'

    customer_tier = fields.Selection([('bronze', 'Bronze'), ('silver', 'Silver'), ('gold', 'Gold'), ],
                                     string='Customer Tier')

    loyalty_discount = fields.Float(string='loyalty_Discount',compute='_compute_loyalty_discount',default=0.0)

    def action_update_tier(self):
        print("hi")
        self.check_customer_tier()



    def check_customer_tier(self):
       sale_order_count= self.env['sale.order'].search_count([('partner_id','=',self.id),('state','=','sale')])
       print(sale_order_count)
       if sale_order_count == 0:
           self.write({ 'loyalty_discount': '0'})
       elif sale_order_count == 1:
           self.write({'customer_tier':'bronze'})
       elif sale_order_count == 2:
           self.write({'customer_tier':'silver'})
       else:
           self.write({'customer_tier':'gold'})

    @api.depends('customer_tier')
    def _compute_loyalty_discount(self):
        for record in self:
            if record.customer_tier == 'bronze':
                record.loyalty_discount =10

            elif record.customer_tier == 'silver':
                record.loyalty_discount = 20

            elif record.customer_tier == 'gold':
                record.loyalty_discount =50
            else:
                record.loyalty_discount = 0