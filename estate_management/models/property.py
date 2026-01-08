from odoo import models, fields

class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Real Estate Property'

    name = fields.Char(string="Property Name", required=True)
    location = fields.Char(string="Location")
    sale_price = fields.Float(string="Sale Price")
    broker_id = fields.Many2one('estate.broker', string="Broker")