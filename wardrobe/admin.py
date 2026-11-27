from django.contrib import admin
from .models import Clothing, Profile

@admin.register(Clothing)
class ClothingAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'color', 'occasion')
    search_fields = ('name', 'category', 'color', 'occasion')
    list_filter = ('category', 'color', 'occasion')

admin.site.register(Profile)