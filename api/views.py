from django.utils import timezone

from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError
from datetime import date

from restaurant.models import Menu, Booking
from .serializers import BookingSerializer, MenuSerializer


class MenuItemView(ListCreateAPIView):
    model = Menu
    queryset = model.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticated]


class SingleMenuItemView(RetrieveUpdateDestroyAPIView):
    model = Menu
    queryset = model.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticated]


class BookingView(ListCreateAPIView):
    model = Booking
    queryset = model.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        value = self.request.query_params.get('date')
        if value is None:
            selected_date = timezone.localdate()
        else:
            try:
                selected_date = date.fromisoformat(value)
            except ValueError:
                raise ValidationError({'date': 'Use a date in YYYY-MM-DD format.'})
        return super().get_queryset().filter(booking_date=selected_date).order_by('id')


class SingleBookingView(RetrieveUpdateDestroyAPIView):
    model = Booking
    queryset = model.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
