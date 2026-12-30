from django.contrib import admin
from .models import User, Doctor, Patient, Speciality
#admin.site.register(User)
#admin.site.register(Doctor)
#admin.site.register(Patient)
#admin.site.register(Speciality)
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'first_name', 'last_name', 'email', 'national_id', 'phone', 'birth_date')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'national_id')
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'first_name', 'last_name', 'email', 'license_number', 'phone')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'license_number')
    list_filter = ('specialties',)
    filter_horizontal = ('specialties',)
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)
@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'first_name', 'last_name', 'email', 'is_staff', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    list_filter = ('is_staff', 'is_active')
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)