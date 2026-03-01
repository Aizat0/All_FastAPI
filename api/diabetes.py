from fastapi import APIRouter
import joblib
from database.schema import DiabetesSchema

diabetes_router = APIRouter(prefix='/diabetes', tags=['Diabetes Predict'])

scaler = joblib.load('scaler (5).pkl')
model = joblib.load('model (5).pkl')


@diabetes_router.post('/')
async def diabetes_predicted(diabetes: DiabetesSchema):
    diabetes_dict = diabetes.dict()


    features = list(diabetes_dict.values())

    scaled_data = scaler.transform([features])
    pred = model.predict_proba(scaled_data)[0]
    probability = float(pred[1])
    if probability > 0.5:
        diabetes_final = "Yes"
    else:
        diabetes_final = "No"

    return {
        "diabetes": diabetes_final,
    }


