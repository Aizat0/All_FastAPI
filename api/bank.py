from fastapi import APIRouter
import joblib
from database.schema import BankSchema

model = joblib.load('model (3).pkl')
scaler = joblib.load('scaler (3).pkl')

bank_router = APIRouter(prefix='/bank', tags=['Bank Predict'])

gender_list = ['male']
education_list = ['Bachelor', 'Doctorate', 'High School', 'Master']
ownership_list = ['OTHER', 'OWN', 'RENT']
loan_list = ['EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE']
previous_list = ['Yes']

@bank_router.post('/predict/', response_model=dict)
async def predict_bank(bank: BankSchema):
    bank_dict = bank.dict()

    person_gender = bank_dict.pop('person_gender')
    person_gender_1_0 = [1 if person_gender == i else 0 for i in gender_list]

    person_education = bank_dict.pop('person_education')
    person_education1_0 = [
        1 if person_education == i else 0 for i in education_list
    ]

    person_home_ownership = bank_dict.pop('person_home_ownership')
    person_home_ownership1_0 = [
        1 if person_home_ownership == i else 0 for i in ownership_list
    ]

    loan_intent = bank_dict.pop('loan_intent')
    loan_intent1_0 = [
        1 if loan_intent == i else 0 for i in loan_list
    ]

    previous_loan_defaults_on_file = bank_dict.pop('previous_loan_defaults_on_file')
    previous_loan_defaults_on_file1_0 = [
        1 if previous_loan_defaults_on_file == i else 0 for i in previous_list
    ]

    bank_data = list(bank_dict.values()) + person_gender_1_0 + person_education1_0 + person_home_ownership1_0 + loan_intent1_0 + previous_loan_defaults_on_file1_0

    scaled_data = scaler.transform([bank_data])
    pred = model.predict(scaled_data)[0]
    final_pred = 'Approved' if pred == 1 else 'Rejected'
    return {"Answer": final_pred}

