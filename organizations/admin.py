from django.contrib import admin
from django_tenants.admin import TenantAdminMixin
from organizations.models import Organization
# Register your models here.

@admin.register(Organization)
class ClientAdmin(TenantAdminMixin, admin.ModelAdmin):
        list_display = ('name', 'created_on')