from django.contrib import admin
from .models import Studentdetails, Bookdetails, Reservation

# Register your models here.

admin.site.register(Studentdetails)
admin.site.register(Bookdetails)
admin.site.register(Reservation)

