from pydantic import BaseModel
from fastapi import FastAPI

app= FastAPI()


class LoanApplication(BaseModel):
    name : str
    age: int
    income: float
    loan_amount : float
    employment_year : int 


@app.post('/predict')
def predict_load(application:LoanApplication):
    #model logic

    approved = (
        application.income > 50000.0
        and application.employment_year > 2
        and application.age >= 21
    )

    return {
        "applicant name":application.name,
        "loan_amount":application.loan_amount,
        "decision":"approved" if approved else "rejected",
        "review_income":application.income,

    }
    