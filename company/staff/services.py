def build_department_tree(departments):
    lookup = {}
    tree = []

    for department in departments:
        lookup[department.id] = {
            "department": department,
            "children": [],
            "employees": list(department.employees.all())
        }

    for department in departments:
        if department.parent_id:
            lookup[department.parent_id]["children"].append(
                lookup[department.id]
            )
        else:
            tree.append(lookup[department.id])

    return tree
