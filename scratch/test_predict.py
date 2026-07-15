import requests
import json

url = "http://localhost:5000/predict"
data = {
    "Age": 34,
    "MonthlyIncome": 3500,
    "TotalWorkingYears": 8,
    "YearsAtCompany": 3,
    "DistanceFromHome": 15,
    "OverTime": "Yes",
    "JobRole": "Sales Representative",
    "JobSatisfaction": 2,
    "EnvironmentSatisfaction": 1,
    "WorkLifeBalance": 2
}

try:
    response = requests.post(url, json=data)
    print("Status Code:", response.status_code)
    print("Response JSON:", json.dumps(response.json(), indent=2))
except Exception as e:
    print("Error:", e)
