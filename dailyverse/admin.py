from django.contrib import admin
from .models import VersetDuJour, Theme, Contact, PrayerRequest

@admin.register(VersetDuJour)
class VersetDuJourAdmin(admin.ModelAdmin):
    list_display = ('date', 'reference', 'created_at')
    list_filter = ('date',)
    search_fields = ('reference', 'verset', 'meditation')
    ordering = ('-date',)

@admin.register(Theme)
class ThemeAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("titre",)}  # slug otomatik
    list_display = ('titre', 'date_debut')
    search_fields = ('titre',)
    ordering = ('-date_debut',)

@admin.register(PrayerRequest)
class PrayerRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'anonymous', 'created_at')
    list_filter = ('anonymous', 'created_at')
    search_fields = ('name', 'email', 'message')


    # Pou Contact
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('nom', 'email', 'date_envoi', 'lu')
    list_filter = ('lu', 'date_envoi')
    search_fields = ('nom', 'email', 'message')
    readonly_fields = ('date_envoi',)
    actions = ['mark_as_read']

    def mark_as_read(self, request, queryset):
        queryset.update(lu=True)
    mark_as_read.short_description = "Mark selected messages as read"