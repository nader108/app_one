from email.policy import default

from odoo import models, fields , api

class Property(models.Model):
    _name="app_one.property"
    _description="Real Estate Property"

    name = fields.Char(required=True)
    description = fields.Text()
    postcode = fields.Char(required=True)
    date_availability = fields.Date()
    expected_price = fields.Float(digits=(0,3))
    selling_price = fields.Float()
    bedrooms = fields.Integer(required=True)
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    garden_orientation = fields.Selection(
        [
            ("north", "North"),
            ("south", "South"),
            ("east", "East"),
            ("west", "West")
    ] , default="north")

    _sql_constraints = [
        ("unique_name","unique(name)","this name is exist")
    ]

    @api.constrains("bedrooms")
    def _check_bedrooms_greaterthanZero(self):
        for rec in self:
            if rec.bedrooms == 0 :
                raise ValueError("bedrooms number")
property()