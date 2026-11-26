
import pandas as pd

data = {
    "Name": [
        "Arun",
        "Meera",
        "Rahul",
        "Anjali",
        "Vishnu"
    ],
    "Email": [
        "arun@gmail.com",
        "meera@gmail.com",
        "rahul@gmail.com",
        "anjali@gmail.com",
        "vishnu@gmail.com"
    ],
    "Phone": [
        "9876543210",
        "9876543211",
        "9876543212",
        "9876543213",
        "9876543214"
    ],
    "Age": [25, 30, 45, 28, 35],
    "Department": [
        "IT",
        "HR",
        "Finance",
        "Sales",
        "IT"
    ]
}

dataframe = pd.DataFrame(data)

dataframe.to_excel(
    "data/input/employees.xlsx",
    index=False
)

print("Sample Excel file created successfully.")
