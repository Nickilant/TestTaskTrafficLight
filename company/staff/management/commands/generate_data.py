from django.core.management.base import BaseCommand
from staff.models import Department, Employee
from datetime import date
import random


class Command(BaseCommand):
    help = "Generate test departments and employees"

    def handle(self, *args, **options):
        self._clear_data()
        departments = self._create_departments()
        self._create_employees(departments)

        self.stdout.write(self.style.SUCCESS("Data generated successfully"))


    def _clear_data(self):
        Employee.objects.all().delete()
        Department.objects.all().delete()


    def _create_departments(self):
        """
        Создаём иерархию:
        1 уровень: 3
        2 уровень: 3
        3 уровень: 3
        4 уровень: 3
        5 уровень: 3
        Итого: 363 подразделения
        """
        departments = []

        level_1 = self._bulk_create_departments(
            prefix="Level 1",
            count=3,
            parent=None
        )
        departments.extend(level_1)

        parents = level_1
        for level in range(2, 6):
            children = []
            for parent in parents:
                children.extend(
                    self._bulk_create_departments(
                        prefix=f"Level {level}",
                        count=3,
                        parent=parent
                    )
                )
            departments.extend(children)
            parents = children

        return departments


    def _bulk_create_departments(self, prefix, count, parent):
        result = []
        for index in range(1, count + 1):
            result.append(
                Department(
                    name=f"{prefix} - {index}",
                    parent=parent
                )
            )
        return Department.objects.bulk_create(result)


    def _create_employees(self, departments):
        """
        Создаём 50 000 сотрудников
        """
        employees = []
        total = 50_000

        for index in range(1, total + 1):
            employees.append(
                Employee(
                    full_name=f"Employee {index}",
                    position=random.choice(
                        ["Developer", "Manager", "QA", "DevOps", "Analyst"]
                    ),
                    hired_at=date(
                        random.randint(2015, 2024),
                        random.randint(1, 12),
                        random.randint(1, 28)
                    ),
                    salary=random.randint(50_000, 200_000),
                    department=random.choice(departments)
                )
            )

            if index % 1000 == 0:
                Employee.objects.bulk_create(employees)
                employees.clear()

        if employees:
            Employee.objects.bulk_create(employees)
