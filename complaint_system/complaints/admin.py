from django.contrib import admin
from .models import Complaint, Category

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'user', 'created_at')
    list_filter = ('status', 'category')
    search_fields = ('title', 'description')

admin.site.register(Category)
