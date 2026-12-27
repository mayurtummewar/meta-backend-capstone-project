from types import SimpleNamespace

from django.test import TestCase
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from api.serializers import BookingSerializer
from api.views import BookingView
from restaurant.forms import BookingForm
from restaurant.models import Booking


class BookingValidationTests(TestCase):
    def test_guest_count_must_be_positive(self):
        data = {"name": "Alex", "no_of_guests": 0, "booking_date": "2030-05-12"}
        self.assertFalse(BookingSerializer(data=data).is_valid())
        self.assertFalse(BookingForm(data=data).is_valid())

    def test_date_filter_defaults_to_today(self):
        Booking.objects.create(name="Today", booking_date=timezone.localdate())
        Booking.objects.create(name="Future", booking_date="2099-01-01")
        view = BookingView()
        view.request = SimpleNamespace(query_params={})
        self.assertEqual(list(view.get_queryset().values_list("name", flat=True)), ["Today"])

    def test_date_filter_and_invalid_date(self):
        Booking.objects.create(name="Alex", booking_date="2030-05-12")
        view = BookingView()
        view.request = SimpleNamespace(query_params={"date": "2030-05-12"})
        self.assertEqual(view.get_queryset().count(), 1)
        view.request = SimpleNamespace(query_params={"date": "invalid"})
        with self.assertRaises(ValidationError):
            view.get_queryset()
