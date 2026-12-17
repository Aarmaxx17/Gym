from django.contrib import admin
from .models import Member

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'city', 'membership')
    search_fields = ('name', 'city')
    list_filter = ('membership', 'city')
