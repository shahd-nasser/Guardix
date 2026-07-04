from django.contrib import admin
from .models import ViolationEvent, CheatingReport
admin.site.register(ViolationEvent)
admin.site.register(CheatingReport)