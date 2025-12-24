from django.views.generic import TemplateView
from .models import Department
from .services import build_department_tree


class DepartmentTreeView(TemplateView):
    template_name = "staff/tree.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        departments = (
            Department.objects
            .select_related("parent")
            .prefetch_related("employees")
        )

        context["tree"] = build_department_tree(departments)
        return context
