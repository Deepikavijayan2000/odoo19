
from odoo import fields, models, api
from dateutil.relativedelta import relativedelta
from odoo.exceptions import ValidationError, UserError


class TestModel(models.Model):
    _name = "test_model"
    _description = "Test Model"
    _order = "id desc"
    _sql_constraints = [
        (
            'check_expected_price_positive',
            'CHECK(expected_price > 0)',
            'The expected price must be strictly positive.'
        ),(
            "check_selling_price_positive",
            "CHECK(selling_price >= 0)",
            "The selling price must be positive."
        ),]


    name = fields.Char(required=True)
    tag_ids = fields.Many2many('property_tag_model', string="Tags")
    property_type=fields.Many2one('property_model',string='Type')
    description = fields.Text()
    postcode = fields.Char()
    date_availability =fields.Date(
    default=lambda self: fields.Date.today() + relativedelta(months=3),
    readonly=True,
    store=True
)
    expected_price = fields.Float(required=True)
    selling_price =fields.Float(default=20000, readonly = True )




    bedrooms = fields.Integer(default="2")
    living_area = fields.Integer(string="Living_area(sqm)")
    facades = fields.Integer()
    garage =fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer(string="Garden_area(Sqm)")
    active = fields.Boolean(default=False)
    garden_orientation = fields.Selection(
        [('manual', ' '), ('North', 'north'), ('South', 'south'),('West','west'),('East','east')])


    total_area= fields.Integer(string="Total_area(sqm)",compute = "_compute_total_area", store=True )
    status = fields.Selection(string='Status', required=True, readonly=True, copy=False,selection=[('manual', ' '), ('n', 'New'), ('r', 'Received'), ('a', 'Accepted'), ('s', 'Sold'),
         ('c', 'Cancelled')],default="n")

    Sales_man= fields.Many2one('res.users', string='Salesperson', index=True, tracking=True,
                                   default=lambda self: self.env.user)
    Buyer = fields.Many2one("res.partner", string="Buyer")
    offer = fields.One2many("offer_model","offer_ids","Offers")
    best_price = fields.Integer(string="Best_price",compute="_compute_best_price",store=True)

    @api.depends("living_area", "garden_area")
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area


    @api.depends('offer')
    def _compute_best_price(self):
            for record in self:
                prices = record.offer.mapped('price')
                if prices:
                    record.best_price = max(prices)
                else:
                    record.best_price = 0.0

    @api.onchange("garden")
    def _garden_onchange(self):
            if self.garden:
                self.garden_orientation='North'
                self.garden_area=10
            else:
                self.garden_orientation = None
                self.garden_area = 0

    def action_do_something(self):
        for record in self:
            if record.status == 'c':
                raise UserError("A cancelled property cannot be sold.")
            record.status = 's'
        return True
    def cancel(self):
        for record in self:
            if record.status == 's':
                raise UserError("A sold property cannot be cancelled.")
            record.status = 'c'

    @api.constrains('selling_price')
    def _check_percentage(self):
        if self.selling_price < self.expected_price*0.9:
            raise ValidationError("The selling price cannot be less than 90% of expected price")

    @api.ondelete(at_uninstall=False)
    def _check_property_state(self):
        for record in self:
            if record.status not in ['n', 'c']:
                raise UserError("Only New or Canceled property can be deleted!")
            # else:
            #     pass



