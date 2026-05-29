from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('student_id', 'phone', 'nickname', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    fieldsets = (
        (None, {'fields': ('student_id', 'phone', 'password')}),
        ('个人信息', {'fields': ('nickname', 'wechat', 'avatar')}),
        ('权限', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('student_id', 'phone', 'password1', 'password2', 'nickname', 'wechat', 'avatar'),
        }),
    )
    search_fields = ('student_id', 'phone', 'nickname')
    ordering = ('-date_joined',)
    filter_horizontal = ('groups', 'user_permissions',)
