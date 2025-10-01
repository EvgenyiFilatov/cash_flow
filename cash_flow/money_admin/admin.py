from django.contrib import admin

from .models import CashFlowRecord, Category, MovementType, Status, SubCategory

admin.site.register(CashFlowRecord)

admin.site.register(Status)

admin.site.register(SubCategory)

admin.site.register(Category)

admin.site.register(MovementType)
