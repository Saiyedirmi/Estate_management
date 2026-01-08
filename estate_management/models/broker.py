from odoo import models, fields, api

class EstateBroker(models.Model):
    _name = 'estate.broker'
    _description = 'Real Estate Broker'

    name = fields.Char(string="Broker Name", required=True)
    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")
    properties = fields.One2many('estate.property', 'broker_id', string="Properties")
    commission_rate = fields.Float(string="Commission Rate (%)", default=5.0)
    total_commission = fields.Float(string="Total Commission", compute="_compute_total_commission")

    @api.depends('properties.sale_price')
    def _compute_total_commission(self):
        for broker in self:
            total = sum(property.sale_price * (broker.commission_rate / 100) for property in broker.properties if property.sale_price)
            broker.total_commission = total
