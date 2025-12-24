from django.urls import path
from .views import DepartmentTreeView

urlpatterns = [
    path("", DepartmentTreeView.as_view(), name="tree"),
]
