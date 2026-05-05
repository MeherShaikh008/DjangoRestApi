from django.contrib import admin
from api.models import Company,Employee
# Register your models here.

class CompanyAdmin(admin.ModelAdmin):
    list_display = ["name",'location','type']
    search_fields = ('name',)
admin.site.register(Company,CompanyAdmin)

class EmployeesAdmin(admin.ModelAdmin):
    list_display=['name','email','address','phone','about','position','company']
    list_filter = ('name',)
admin.site.register(Employee,EmployeesAdmin)