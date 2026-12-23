from odoo.exceptions import UserError
from odoo.tests import Form, TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestEstateProperty(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env["res.partner"].create({"name": "Test Buyer"})
        cls.property = cls.env["estate.property"].create({
            "name": "Test House",
            "expected_price": 100000,
        })

    def _create_offer(self):
        return self.env["estate.property.offer"].create({
            "partner_id": self.partner.id,
            "property_id": self.property.id,
            "price": 95000,
        })

    def test_cannot_sell_without_accepted_offer(self):
        # No offer at all
        with self.assertRaises(UserError):
            self.property.action_sold()

        # An offer that is not accepted
        self._create_offer()
        with self.assertRaises(UserError):
            self.property.action_sold()

    def test_sell_and_block_new_offers(self):
        self._create_offer().action_accept()
        self.property.action_sold()
        self.assertEqual(self.property.state, "sold")

        with self.assertRaises(UserError):
            self._create_offer()

    def test_garden_reset(self):
        form = Form(self.env["estate.property"])
        form.garden = True
        form.garden_area = 50
        form.garden_orientation = "south"

        form.garden = False

        self.assertEqual(form.garden_area, 0)
        self.assertFalse(form.garden_orientation)