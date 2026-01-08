from odoo import models, fields, api

class BrokerCommission(models.Model):
    _name = 'broker.commission'
    _description = 'Broker Commission'

    broker_id = fields.Many2one('estate.broker', string='Broker', required=True)
    property_id = fields.Many2one('estate.property', string='Property', required=True)
    commission_amount = fields.Float(string='Commission Amount', compute='_compute_commission')

    @api.depends('broker_id.commission_rate', 'property_id.sale_price')
    def _compute_commission(self):
        for record in self:
            if record.property_id.sale_price and record.broker_id.commission_rate:
                record.commission_amount = (record.property_id.sale_price * record.broker_id.commission_rate) / 100
            else:
                record.commission_amount = 0.0
