from django.utils import timezone
from django.contrib import admin
from .models import Appointment
#admin.site.register(Appointment)
@admin.action(description='Confirmer')
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')

class DateAppointmentFilter(admin.SimpleListFilter):
    title = 'Date de rendez-vous'
    parameter_name = 'appointment_period'
    def lookups(self, request, model_admin):
        return (('today', 'Today'),('upcoming', 'Upcoming'),('past', 'Past'),)
    def queryset(self, request, queryset):
            today = timezone.localdate()
            if self.value() == 'today':
                return queryset.filter(appointment_date__date=today)
            elif self.value() == 'upcoming':
                return queryset.filter(appointment_date__date__gt=today)
            elif self.value() == 'past':
                return queryset.filter(
                    appointment_date__date__lt=today)
            return queryset

@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    list_display = (
    'id', 'reason', 'status',
    'duration_minutes', 'appointment_date',
    'doctor', 'patient',
)
    
    actions = [confirmed_appointment]
    list_filter = (DateAppointmentFilter, 'status', 'doctor', 'patient')
    list_editable = ('status',)
    search_fields = ('doctor__username',)
    list_per_page = 1
    ordering = ('appointment_date',)
    fieldsets = (
    ('Appointment Information', {
    'fields': ('reason', 'status')
    }),
    ('Appointment Details', {
    'fields': ('duration_minutes',
    'appointment_date', 'doctor', 'patient')
    }),
    ('Non Editable', {
    'fields': ('created_at', 'updated_at')
    }),
    )
    readonly_fields = ('created_at', 'updated_at')
    @admin.action(description='Confirmer les RDV',
    permissions=['change'])
    def mark_as_confirmed(modeladmin, request, queryset):
        queryset.update(status='CONFIRMED')
    @admin.action(description='Annuler les RDV',
    permissions=['change'])
    def mark_as_cancelled(modeladmin, request, queryset):
        queryset.update(status='CANCELLED')
# Dans AppointmentAdminPerso
# Ajouter aux autres options :
    actions = [mark_as_confirmed, mark_as_cancelled]
