from odoo import models, fields, api
from odoo.exceptions import UserError
import base64
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch

class RealEstateInvoice(models.Model):
    _name = 'real.estate.invoice'
    _description = 'Real Estate Invoice'

    transaction_id = fields.Many2one('real.estate.transaction', string="Transaction")
    amount_due = fields.Float(string="Amount Due")
    amount_paid = fields.Float(string="Amount Paid")
    invoice_date = fields.Date(string="Invoice Date", default=fields.Date.today)
    due_date = fields.Date(string="Due Date")
    status = fields.Selection([('paid', 'Paid'), ('unpaid', 'Unpaid')], string="Status", default='unpaid')

    invoice_number = fields.Char(string="Invoice Number", default='New')
    customer_name = fields.Char(string="Customer Name", compute="_compute_customer_name", store=True)
    property_name = fields.Char(string="Property", compute="_compute_property_name", store=True)

    @api.depends('transaction_id.buyer_id')
    def _compute_customer_name(self):
        for record in self:
            record.customer_name = record.transaction_id.buyer_id.name if record.transaction_id.buyer_id else ""

    @api.depends('transaction_id.property_id')
    def _compute_property_name(self):
        for record in self:
            record.property_name = record.transaction_id.property_id.name if record.transaction_id.property_id else ""

    def _generate_pdf_content(self):
        """Generate PDF content"""
        buffer = BytesIO()
        pdf = canvas.Canvas(buffer, pagesize=letter)

        # Title
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(1 * inch, 10.5 * inch, "REAL ESTATE INVOICE")

        # Invoice Information
        pdf.setFont("Helvetica", 12)
        pdf.drawString(1 * inch, 9.5 * inch, f"Invoice Number: {self.invoice_number}")
        pdf.drawString(1 * inch, 9.0 * inch, f"Customer: {self.customer_name}")
        pdf.drawString(1 * inch, 8.5 * inch, f"Property: {self.property_name}")
        pdf.drawString(1 * inch, 8.0 * inch, f"Invoice Date: {self.invoice_date}")
        pdf.drawString(1 * inch, 7.5 * inch, f"Due Date: {self.due_date}")

        # Amounts
        pdf.drawString(1 * inch, 6.5 * inch, f"Amount Due: ${self.amount_due:,.2f}")
        pdf.drawString(1 * inch, 6.0 * inch, f"Amount Paid: ${self.amount_paid:,.2f}")
        pdf.drawString(1 * inch, 5.5 * inch, f"Balance: ${(self.amount_due - self.amount_paid):,.2f}")
        pdf.drawString(1 * inch, 5.0 * inch, f"Status: {self.status.upper()}")

        # Signature
        pdf.setFont("Helvetica-Oblique", 10)
        pdf.drawString(1 * inch, 2.0 * inch, "Thank you for your business!")

        pdf.save()
        buffer.seek(0)
        return buffer.read()

    def action_download_pdf(self):
        """Download PDF file"""
        try:
            pdf_content = self._generate_pdf_content()

            # Create attachment record
            attachment = self.env['ir.attachment'].create({
                'name': f'invoice_{self.invoice_number}.pdf',
                'type': 'binary',
                'datas': base64.b64encode(pdf_content),
                'res_model': 'real.estate.invoice',
                'res_id': self.id,
                'mimetype': 'application/pdf'
            })

            # Download file
            return {
                'type': 'ir.actions.act_url',
                'url': f'/web/content/{attachment.id}?download=true',
                'target': 'new',
            }

        except Exception as e:
            raise UserError(f"Error generating PDF: {str(e)}")

    def action_mark_paid(self):
        self.write({'status': 'paid', 'amount_paid': self.amount_due})

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('invoice_number', 'New') == 'New':
                vals['invoice_number'] = self.env['ir.sequence'].next_by_code('real.estate.invoice') or 'New'
        return super().create(vals_list)