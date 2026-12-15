from datetime import timedelta
from odoo.exceptions import UserError
from odoo import api, fields, models


class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Real Estate Property Offer"
    _order = "price desc"

    _check_price = models.Constraint(
        "CHECK(price > 0)",
        "The offer price must be strictly positive.",
    )

    price = fields.Float()
    status = fields.Selection(
        selection=[
            ("accepted", "Accepted"),
            ("refused", "Refused"),
        ],
        copy=False,
    )
    partner_id = fields.Many2one("res.partner", string="Partner", required=True)
    property_id = fields.Many2one("estate.property", string="Property", required=True)
    validity = fields.Integer(default=7, string="Validity (days)")
    date_deadline = fields.Date(
        compute="_compute_date_deadline",
        inverse="_inverse_date_deadline",
        string="Deadline",
    )
    property_type_id = fields.Many2one(
    "estate.property.type",
    related="property_id.property_type_id",
    store=True,
)

    @api.depends("create_date", "validity")
    def _compute_date_deadline(self):
        for record in self:
            base_date = (
                record.create_date.date()
                if record.create_date
                else fields.Date.today()
            )
            record.date_deadline = base_date + timedelta(days=record.validity or 0)
    @api.model_create_multi
    def create(self, vals_list):
        Property = self.env["estate.property"]
        for vals in vals_list:
            if vals.get("property_id"):
                prop = Property.browse(vals["property_id"])
                offer_price = vals.get("price", 0.0)
                if prop.offer_ids and offer_price < max(prop.offer_ids.mapped("price")):
                    raise UserError(
                        _("The offer amount cannot be lower than an existing offer (%.2f).")
                        % max(prop.offer_ids.mapped("price"))
                    )
                if prop.state == "new":
                    prop.state = "offer_received"
        return super().create(vals_list)

    def _inverse_date_deadline(self):
        for record in self:
            base_date = (
                record.create_date.date()
                if record.create_date
                else fields.Date.today()
            )
            if record.date_deadline:
                record.validity = (record.date_deadline - base_date).days
            else:
                record.validity = 0
    def action_accept(self):
        for record in self:
            if record.status == "refused":
                raise UserError("Refused offers cannot be accepted.")
            already_accepted = record.property_id.offer_ids.filtered(
                lambda o: o.id != record.id and o.status == "accepted"
            )
            if already_accepted:
                raise UserError("Only one offer can be accepted for a given property.")
            record.status = "accepted"
            record.property_id.partner_id = record.partner_id
            record.property_id.selling_price = record.price
        return True

    def action_refuse(self):
        for record in self:
            if record.status == "accepted":
                raise UserError("Accepted offers cannot be refused.")
            record.status = "refused"
        return True