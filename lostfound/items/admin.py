from django.contrib import admin
from .models import Item, Claim, Comment, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon')

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'item_type', 'type', 'status', 'location', 'author', 'created_at')
    list_filter = ('type', 'item_type', 'status', 'created_at')
    search_fields = ('title', 'location', 'description', 'author__student_id')
    date_hierarchy = 'created_at'

@admin.register(Claim)
class ClaimAdmin(admin.ModelAdmin):
    list_display = ('item', 'claimant', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('item__title', 'claimant__student_id')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('item', 'author', 'content', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('item__title', 'author__student_id', 'content')
