from odoo import models, fields

class RealEstateTransaction(models.Model):
    _name = 'real.estate.transaction'
    _description = 'Real Estate Transaction'

    property_id = fields.Many2one('real.estate', string="Property")
    buyer_id = fields.Many2one('res.partner', string="Buyer")
    sale_date = fields.Date(string="Sale Date", default=fields.Date.today)
    sale_price = fields.Float(string="Sale Price")
    status = fields.Selection([('completed', 'Completed'), ('pending', 'Pending')], string="Status", default='pending')