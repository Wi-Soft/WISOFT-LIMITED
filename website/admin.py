from django.contrib import admin

from .models import Category, Company, Product, PortfolioRating


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name', 'location', 'description', 'about', 'products_dealt')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'sku', 'company', 'category', 'price', 'stock', 'is_low_stock', 'image_preview')
    list_filter = ('company', 'category')
    search_fields = ('name', 'sku', 'barcode', 'description')
    readonly_fields = ('image_preview',)
    fields = (
        'name', 'sku', 'barcode', 'company', 'category', 'description',
        'price', 'stock', 'low_stock_alert', 'image', 'image_preview',
    )

    def image_preview(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html('<img src="{}" style="height:70px;object-fit:cover;border-radius:6px">', obj.image.url)
        return 'No image uploaded'

    image_preview.short_description = 'Image Preview'


@admin.register(PortfolioRating)
class PortfolioRatingAdmin(admin.ModelAdmin):
    list_display = ('user', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('user__username', 'comment')

