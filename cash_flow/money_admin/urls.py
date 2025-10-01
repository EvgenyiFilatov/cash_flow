from django.urls import path

from .views import (CashFlowCreateView, CashFlowDeleteView, CashFlowListView,
                    CashFlowUpdateView, CategoryCreateView, CategoryDeleteView,
                    CategoryListView, CategoryUpdateView,
                    MovementTypeCreateView, MovementTypeDeleteView,
                    MovementTypeListView, MovementTypeUpdateView,
                    StatusCreateView, StatusDeleteView, StatusListView,
                    StatusUpdateView, SubCategoryCreateView,
                    SubCategoryDeleteView, SubCategoryListView,
                    SubCategoryUpdateView)

urlpatterns = [
    path("", CashFlowListView.as_view(), name="cashflow_list"),
    path("create/", CashFlowCreateView.as_view(), name="cashflow_create"),
    path(
        "edit/<int:pk>/",
        CashFlowUpdateView.as_view(),
        name="cashflow_create"
    ),
    path(
        "delete/<int:pk>/",
        CashFlowDeleteView.as_view(),
        name="cashflow_delete"
    ),
    path("status/", StatusListView.as_view(), name="status_list"),
    path("status/create/", StatusCreateView.as_view(), name="status_form"),
    path(
        "status/edit/<int:pk>/",
        StatusUpdateView.as_view(),
        name="status_form"
    ),
    path(
        "status/delete/<int:pk>/",
        StatusDeleteView.as_view(),
        name="status_confirm_delete",
    ),
    path("type/", MovementTypeListView.as_view(), name="type_list"),
    path("type/create/", MovementTypeCreateView.as_view(), name="type_form"),
    path(
        "type/edit/<int:pk>/",
        MovementTypeUpdateView.as_view(),
        name="type_form"
    ),
    path(
        "type/delete/<int:pk>/",
        MovementTypeDeleteView.as_view(),
        name="type_confirm_delete",
    ),
    path("category/", CategoryListView.as_view(), name="category_list"),
    path(
        "category/create/",
        CategoryCreateView.as_view(),
        name="category_form"
    ),
    path(
        "category/edit/<int:pk>/",
        CategoryUpdateView.as_view(),
        name="category_form"
    ),
    path(
        "category/delete/<int:pk>/",
        CategoryDeleteView.as_view(),
        name="category_confirm_delete",
    ),
    path("subcategory/", SubCategoryListView.as_view(), name="subcategory_list"),
    path(
        "subcategory/create/",
        SubCategoryCreateView.as_view(),
        name="subcategory_form"
    ),
    path(
        "subcategory/edit/<int:pk>/",
        SubCategoryUpdateView.as_view(),
        name="subcategory_form",
    ),
    path(
        "subcategory/delete/<int:pk>/",
        SubCategoryDeleteView.as_view(),
        name="subcategory_confirm_delete",
    ),
]
