from django.contrib import admin
from .models import Category, Photo


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'photo_count']
    list_filter = ['name']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}

    def photo_count(self, obj):
        return obj.photo_set.count()

    photo_count.short_description = 'Количество фото'


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_featured', 'order', 'created_at', 'image_preview']
    list_filter = ['category', 'is_featured', 'created_at']
    search_fields = ['title', 'description']
    list_editable = ['is_featured', 'order']
    readonly_fields = ['image_preview']
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'category', 'image', 'image_preview')
        }),
        ('Дополнительно', {
            'fields': ('description', 'is_featured', 'order')
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" style="max-height: 200px; max-width: 200px;" />'
        return "Нет изображения"

    image_preview.allow_tags = True
    image_preview.short_description = 'Предпросмотр'