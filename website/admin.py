from django.contrib import admin

from .models import Category, Company, Product, StockMovement, PortfolioRating, CustomerOrder, OrderItem, Tile, TileShopOrder, TileShopOrderItem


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


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ('product', 'movement_type', 'quantity', 'status', 'created_at')
    list_filter = ('movement_type', 'status')
    list_editable = ('status',)


@admin.register(PortfolioRating)
class PortfolioRatingAdmin(admin.ModelAdmin):
    list_display = ('user', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('user__username', 'comment')


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product', 'quantity', 'total_amount')


@admin.register(CustomerOrder)
class CustomerOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'status', 'full_name', 'phone', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer__username', 'full_name', 'phone', 'address')
    inlines = [OrderItemInline]


@admin.register(Tile)
class TileAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'category', 'size', 'price', 'stock')
    search_fields = ('name', 'brand', 'category')
    list_filter = ('category', 'material', 'finish')


class TileShopOrderItemInline(admin.TabularInline):
    model = TileShopOrderItem
    extra = 0
    readonly_fields = ('tile', 'quantity', 'price')


@admin.register(TileShopOrder)
class TileShopOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'phone', 'total_amount', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer_name', 'phone', 'email')
    inlines = [TileShopOrderItemInline]