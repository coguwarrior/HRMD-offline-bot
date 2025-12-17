import pandas as pd

def load_hr_data(file_path):
    xls = pd.ExcelFile(file_path)
    employees = {}

    for sheet in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=sheet)

        # Expecting columns: Field | Details
        if "Field" not in df.columns or "Details" not in df.columns:
            continue

        emp_data = dict(
            zip(
                df["Field"].str.lower().str.strip(),
                df["Details"].astype(str)
            )
        )

        # Use employee NAME as key
        emp_name = emp_data.get("name", sheet).lower()
        employees[emp_name] = emp_data

    return employees
