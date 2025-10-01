from django import forms

from .models import CashFlowRecord


class CashFlowRecordForm(forms.ModelForm):
    class Meta:
        model = CashFlowRecord
        fields = [
            'manual_date',
            'status',
            'movement_type',
            'category',
            'subcategory',
            'amount',
            'comment',
        ]
        widgets = {
            'manual_date': forms.DateInput(attrs={'type': 'date'}),
        }
