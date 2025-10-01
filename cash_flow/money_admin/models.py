from django.core.exceptions import ValidationError
from django.db import models


class Status(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class MovementType(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Category(models.Model):
    movement_type = models.ForeignKey(
        MovementType,
        on_delete=models.CASCADE,
        related_name='categories'
    )
    name = models.CharField(max_length=100)

    class Meta:
        unique_together = ('movement_type', 'name')

    def __str__(self):
        return self.name


class SubCategory(models.Model):
    category = models.ForeignKey(
        Category, related_name="subcategories", on_delete=models.CASCADE
    )
    name = models.CharField(max_length=100)

    class Meta:
        unique_together = ("category", "name")

    def __str__(self):
        return f"{self.category.name} - {self.name}"


class CashFlowRecord(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    manual_date = models.DateField(null=True, blank=True, verbose_name="Дата создания записи")

    status = models.ForeignKey(Status, on_delete=models.PROTECT)
    movement_type = models.ForeignKey(MovementType, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    subcategory = models.ForeignKey(SubCategory, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Сумма, руб")
    comment = models.TextField(blank=True, null=True)

    def clean(self):
        if self.category.movement_type != self.movement_type:
            raise ValidationError("Категория не соответствует выбранному типу движения денежных средств.")

        if self.subcategory.category != self.category:
            raise ValidationError("Подкатегория не принадлежит выбранной категории.")

    def __str__(self):
        return f"{self.manual_date or self.created_at.date()} - {self.status} - {self.movement_type} - {self.amount} руб."
