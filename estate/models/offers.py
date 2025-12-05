from dateutil.relativedelta import relativedelta
from odoo import fields, models,api
from odoo.exceptions import ValidationError



class OfferModel(models.Model):
    _name = 'offer_model'
    _description ='OfferModel'
    _order = "price desc"
    _sql_constraints = [
        (    'expected_price',
            'CHECK(price > 1)',
            'The Offer price must be strictly positive.'
        )]

    offer_ids=fields.Many2one("test_model")
    date = fields.Date(
        default=lambda self: fields.Date.today(),
        readonly=True,
        store=True
    )
    price = fields.Float(required= True)
    partner = fields.Many2one("res.partner", string="Partner")
    validity= fields.Integer("Validity", store=True)
    Deadline = fields.Date(string="Deadline" ,compute="_compute_date",inverse="_inverse_date", store=True)
    @api.depends("date","validity")
    def _compute_date(self):
        for record in self:
            record.Deadline = record.date + relativedelta(days=record.validity)

    def _inverse_date(self):
            for record in self:
                    if record.Deadline < record.date:
                        record.validity=0
                    else:
                        inv_val=record.Deadline - record.date
                        record.validity = inv_val.days


    status = fields.Selection([('manual', ' '),('n', 'Accepted'), ('r', 'Refused')], default='manual')
    def action_confirm(self):
        for record in self:
            record.status="n"
            self.offer_ids.Buyer = self.partner
            self.offer_ids.selling_price=self.price
            # record.offer.Buyer = record.offer_ids.Buyer
        return True
    def action_set_done(self):
        for record in self:
            record.status="r"
        return True

    @api.model
    def create(self, vals):

        existing_offers = self.env['offer_model'].search(
            [('offer_ids', '=', vals['offer_ids']), ('price', '>=', vals['price'])])
        if existing_offers:
            raise ValidationError("The offer price cannot be lower than an existing offer.")


        self.env['test_model'].browse(vals['offer_ids']).write({'status': 'r'})
        return super().create(vals)