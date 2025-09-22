from django.contrib import admin
from .models import Post, Category, Location


class PostAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'is_published',
        'category',
        'location',
        'author',
        'pub_date'
    ]
    list_editable = [
        'is_published',
        'location',
        'category'
    ]
    search_fields = ['title']
    list_filter = [
        'location',
        'category',
        'pub_date'
    ]


class PostInline(admin.TabularInline):
    model = Post
    extra = 1


class CategoryAdmin(admin.ModelAdmin):
    inlines = [PostInline]
    list_display = [
        'title',
        'is_published',
        'description'
    ]
    list_editable = [
        'is_published',
        'description'
    ]
    search_fields = ['title']
    list_filter = ['is_published']


class LocationAdmin(admin.ModelAdmin):
    inlines = [PostInline]
    list_display = [
        'name',
        'is_published'
    ]
    list_editable = ['is_published']
    search_fields = ['name']
    list_filter = ['is_published']


admin.site.register(Post, PostAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Location, LocationAdmin)
