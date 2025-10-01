from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import CashFlowRecordForm
from .models import CashFlowRecord, Category, MovementType, Status, SubCategory


class CashFlowListView(ListView):
    model = CashFlowRecord
    template_name = "cashflow_list.html"
    context_object_name = "records"

    def get_queryset(self):
        qs = (
            super()
            .get_queryset()
            .select_related("status", "movement_type", "category", "subcategory")
        )
        date_from = self.request.GET.get("date_from")
        date_to = self.request.GET.get("date_to")
        status_id = self.request.GET.get("status")
        movement_type_id = self.request.GET.get("movement_type")
        category_id = self.request.GET.get("category")
        subcategory_id = self.request.GET.get("subcategory")

        if date_from:
            qs = qs.filter(
                Q(manual_date__gte=date_from)
                | Q(manual_date__isnull=True, created_at__date__gte=date_from)
            )
        if date_to:
            qs = qs.filter(
                Q(manual_date__lte=date_to)
                | Q(manual_date__isnull=True, created_at__date__lte=date_to)
            )
        if status_id:
            qs = qs.filter(status_id=status_id)
        if movement_type_id:
            qs = qs.filter(movement_type_id=movement_type_id)
        if category_id:
            qs = qs.filter(category_id=category_id)
        if subcategory_id:
            qs = qs.filter(subcategory_id=subcategory_id)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "statuses": Status.objects.all(),
                "movement_types": MovementType.objects.all(),
                "categories": Category.objects.all(),
                "subcategories": SubCategory.objects.all(),
                "filters": self.request.GET,
            }
        )
        return context


class CashFlowCreateView(CreateView):
    model = CashFlowRecord
    form_class = CashFlowRecordForm
    template_name = "cashflow_create.html"
    success_url = reverse_lazy("cashflow_list")


class CashFlowUpdateView(UpdateView):
    model = CashFlowRecord
    form_class = CashFlowRecordForm
    template_name = "cashflow_create.html"
    success_url = reverse_lazy("cashflow_list")


class CashFlowDeleteView(DeleteView):
    model = CashFlowRecord
    template_name = "cashflow_delete.html"
    success_url = reverse_lazy("cashflow_list")


class StatusListView(ListView):
    model = Status
    template_name = "status_list.html"


class StatusCreateView(CreateView):
    model = Status
    fields = ["name"]
    template_name = "status_form.html"
    success_url = reverse_lazy("status_list")


class StatusUpdateView(UpdateView):
    model = Status
    fields = ["name"]
    template_name = "status_form.html"
    success_url = reverse_lazy("status_list")


class StatusDeleteView(DeleteView):
    model = Status
    template_name = "status_confirm_delete.html"
    success_url = reverse_lazy("status_list")


class MovementTypeListView(ListView):
    model = MovementType
    template_name = "type_list.html"


class MovementTypeCreateView(CreateView):
    model = MovementType
    fields = ["name"]
    template_name = "type_form.html"
    success_url = reverse_lazy("type_list")


class MovementTypeUpdateView(UpdateView):
    model = MovementType
    fields = ["name"]
    template_name = "type_form.html"
    success_url = reverse_lazy("type_list")


class MovementTypeDeleteView(DeleteView):
    model = MovementType
    template_name = "type_confirm_delete.html"
    success_url = reverse_lazy("type_list")


class CategoryListView(ListView):
    model = Category
    # fields = ["movement_type", "name"]
    template_name = "category_list.html"


class CategoryCreateView(CreateView):
    model = Category
    fields = ["movement_type", "name"]
    template_name = "category_form.html"
    success_url = reverse_lazy("category_list")


class CategoryUpdateView(UpdateView):
    model = Category
    fields = ["movement_type", "name"]
    template_name = "category_form.html"
    success_url = reverse_lazy("category_list")


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = "category_confirm_delete.html"
    success_url = reverse_lazy("category_list")


class SubCategoryListView(ListView):
    model = SubCategory
    # fields = ["category", "name"]
    template_name = "subcategory_list.html"


class SubCategoryCreateView(CreateView):
    model = SubCategory
    fields = ["category", "name"]
    template_name = "subcategory_form.html"
    success_url = reverse_lazy("subcategory_list")


class SubCategoryUpdateView(UpdateView):
    model = SubCategory
    fields = ["category", "name"]
    template_name = "subcategory_form.html"
    success_url = reverse_lazy("subcategory_list")


class SubCategoryDeleteView(DeleteView):
    model = SubCategory
    template_name = "subcategory_confirm_delete.html"
    success_url = reverse_lazy("subcategory_list")
