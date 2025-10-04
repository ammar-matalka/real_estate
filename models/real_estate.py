from odoo import models, fields, api
from odoo.exceptions import UserError


class RealEstate(models.Model):
    _name = 'real.estate'
    _description = 'Real Estate Property'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string="Property Name", required=True)
    location = fields.Char(string="Location")
    property_type_id = fields.Many2one('real.estate.property.type', string="Property Type")
    price = fields.Float(string="Price")
    expected_price = fields.Float(string="Expected Price")
    selling_price = fields.Float(string="Selling Price")
    best_offer = fields.Float(string="Best Offer", compute="_compute_best_offer", store=True)
    salesperson_id = fields.Many2one('res.users', string="Salesperson", default=lambda self: self.env.user)
    buyer_id = fields.Many2one('res.partner', string="Buyer")

    state = fields.Selection([
        ('new', 'New'),
        ('offer_received', 'Offer Received'),
        ('offer_accepted', 'Offer Accepted'),
        ('sold', 'Sold'),
        ('canceled', 'Canceled'),
    ], string="Status", default='new', tracking=True)

    date_availability = fields.Date(string="Available From", default=fields.Date.today)
    date_sold = fields.Date(string="Sold On")
    bedrooms = fields.Integer(string="Bedrooms", default=1)
    bathrooms = fields.Integer(string="Bathrooms", default=1)
    has_garage = fields.Boolean(string="Has Garage")
    living_area = fields.Float(string="Living Area (sqm)")
    garden_area = fields.Float(string="Garden Area (sqm)", default=0.0)
    total_area = fields.Float(string="Total Area (sqm)", compute="_compute_total_area", store=True)
    description = fields.Text(string="Description")
    image = fields.Binary(string="Property Image")


    @api.depends('living_area', 'garden_area')
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area

    @api.depends('selling_price')
    def _compute_best_offer(self):
        for record in self:
            record.best_offer = record.selling_price if record.selling_price else 0.0

    def action_sold(self):
        for record in self:
            if not record.buyer_id:
                raise UserError("A buyer must be specified before selling")
            if not record.selling_price:
                raise UserError("Selling price must be specified")

            record.state = 'sold'
            record.date_sold = fields.Date.today()

            transaction = self.env['real.estate.transaction'].create({
                'property_id': record.id,
                'buyer_id': record.buyer_id.id,
                'sale_date': fields.Date.today(),
                'sale_price': record.selling_price,
                'status': 'completed',
            })

            invoice = self.env['real.estate.invoice'].create({
                'transaction_id': transaction.id,
                'amount_due': record.selling_price,
                'amount_paid': 0.0,
                'invoice_date': fields.Date.today(),
                'due_date': fields.Date.add(fields.Date.today(), days=30),
                'status': 'unpaid',
            })

            return {
                'type': 'ir.actions.act_window',
                'name': 'Invoice Created',
                'res_model': 'real.estate.invoice',
                'res_id': invoice.id,
                'view_mode': 'form',
                'target': 'current',
            }

    def action_cancel(self):
        self.write({'state': 'canceled'})

    def action_set_new(self):
        """Reset property to new state"""
        self.write({'state': 'new', 'date_sold': False})

    def action_view_invoices(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Property Invoices',
            'res_model': 'real.estate.invoice',
            'view_mode': 'tree,form',
            'domain': [('transaction_id.property_id', '=', self.id)],
        }