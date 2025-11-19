from django.contrib import admin
from .models import Registration, Category, Goods

admin.site.register(Registration)

#admin.site.register(Category)
#admin.site.register(Goods)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields={'slug':('name',)}

@admin.register(Goods)
class GoodsAdmin(admin.ModelAdmin):
    prepopulated_fields={'slug':('name',)}
