from text_utils import normalize

def answer_question(question, employees):
    q = normalize(question)

    for emp_name, emp_data in employees.items():
        if normalize(emp_name) in q:

            for field, value in emp_data.items():
                if normalize(field) in q:
                    return f"{field.title()}: {value}"

            return "Field not found for this employee"

    return "Employee not found"
