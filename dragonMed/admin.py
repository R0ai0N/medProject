from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Category)
admin.site.register(Doctor)
admin.site.register(MedService)
admin.site.register(Appointment)
admin.site.register(Review)

