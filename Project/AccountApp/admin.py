from django.contrib import admin
from .models import User, Doctor, Patient, Speciality

admin.site.register(User)
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        if not change:obj.set_password(obj.password)
        super().save_model(request, obj, form, change)
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        if not change:obj.set_password(obj.password)
        super().save_model(request, obj, form, change)
admin.site.register(Speciality)
