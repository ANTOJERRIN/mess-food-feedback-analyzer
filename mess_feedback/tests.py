from django.test import Client, SimpleTestCase


class RatingFlowTests(SimpleTestCase):
    def test_form_returns_a_prediction(self):
        client = Client(enforce_csrf_checks=True)
        form = client.get("/")
        self.assertContains(form, "Estimate rating")
        token = form.cookies["csrftoken"].value
        result = client.post("/", {
            "csrfmiddlewaretoken": token,
            "food_quality": 4,
            "cleanliness": 4,
            "quantity": 3,
            "taste": 5,
        })
        self.assertContains(result, "Estimated rating")
        self.assertTrue(1 <= result.context["prediction"] <= 5)

    def test_out_of_range_values_return_field_errors(self):
        result = self.client.post("/", {
            "food_quality": 7,
            "cleanliness": 4,
            "quantity": 3,
            "taste": 5,
        })
        self.assertIn("food_quality", result.context["form"].errors)
        self.assertIsNone(result.context["prediction"])
