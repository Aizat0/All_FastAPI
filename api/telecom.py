from fastapi import APIRouter
import joblib
from database.schema import TelecomSchema

model = joblib.load('model (7).pkl')
scaler = joblib.load('scaler (7).pkl')

telecom_router = APIRouter(prefix='/telecom', tags=['Telecom Predict'])

gender_list = ['Male']
Partner_list = ['Yes']
Dependents_list = ['Yes']
PhoneService_list = ['Yes']
MultipleLines_list = ['No phone service', 'Yes']
InternetService_list = ['Fiber optic', 'No']
OnlineSecurity_list = ['No internet service', 'Yes']
OnlineBackup_list = ['No internet service', 'Yes']
DeviceProtection_list = ['No internet service', 'Yes']
TechSupport_list = ['No internet service', 'Yes']
StreamingTV_list = ['No internet service', 'Yes']
StreamingMovies_list = ['No internet service', 'Yes']
Contract_list = ['One year', 'Two year']
PaperlessBilling_list = ['Yes']
PaymentMethod_list = ['Credit card (automatic)', 'Electronic check', 'Mailed check']


@telecom_router.post('/predict/', response_model=dict)
async def predict_telecom(telecom: TelecomSchema):
    telecom_dict = telecom.dict()

    gender = telecom_dict.pop('gender')
    gender1_0 = [1 if gender == i else 0 for i in gender_list]

    Partner = telecom_dict.pop('Partner')
    Partner1_0 = [1 if Partner == i else 0 for i in Partner_list]

    Dependents = telecom_dict.pop('Dependents')
    Dependents1_0 = [1 if Dependents == i else 0 for i in Dependents_list]

    PhoneService = telecom_dict.pop('PhoneService')
    PhoneService1_0 = [1 if PhoneService == i else 0 for i in PhoneService_list]

    MultipleLines = telecom_dict.pop('MultipleLines')
    MultipleLines1_0 = [1 if MultipleLines == i else 0 for i in MultipleLines_list]

    InternetService = telecom_dict.pop('InternetService')
    InternetService1_0 = [1 if InternetService == i else 0 for i in InternetService_list]

    OnlineSecurity = telecom_dict.pop('OnlineSecurity')
    OnlineSecurity1_0 = [1 if OnlineSecurity == i else 0 for i in OnlineSecurity_list]

    OnlineBackup = telecom_dict.pop('OnlineBackup')
    OnlineBackup1_0 = [1 if OnlineBackup == i else 0 for i in OnlineBackup_list]

    DeviceProtection = telecom_dict.pop('DeviceProtection')
    DeviceProtection1_0 = [1 if DeviceProtection == i else 0 for i in DeviceProtection_list]

    TechSupport = telecom_dict.pop('TechSupport')
    TechSupport1_0 = [1 if TechSupport == i else 0 for i in TechSupport_list]

    StreamingTV = telecom_dict.pop('StreamingTV')
    StreamingTV1_0 = [1 if StreamingTV == i else 0 for i in StreamingTV_list]

    StreamingMovies = telecom_dict.pop('StreamingMovies')
    StreamingMovies1_0 = [1 if StreamingMovies == i else 0 for i in StreamingMovies_list]

    Contract = telecom_dict.pop('Contract')
    Contract1_0 = [1 if Contract == i else 0 for i in Contract_list]

    PaperlessBilling = telecom_dict.pop('PaperlessBilling')
    PaperlessBilling1_0 = [1 if PaperlessBilling == i else 0 for i in PaperlessBilling_list]

    PaymentMethod = telecom_dict.pop('PaymentMethod')
    PaymentMethod1_0 = [1 if PaymentMethod == i else 0 for i in PaymentMethod_list]


    telecom_data = list(telecom_dict.values()) + gender1_0 + Partner1_0 + Dependents1_0 + PhoneService1_0 + MultipleLines1_0 + InternetService1_0 + OnlineSecurity1_0 + OnlineBackup1_0 + DeviceProtection1_0 + TechSupport1_0 + StreamingTV1_0 + StreamingMovies1_0 + Contract1_0 + PaperlessBilling1_0 + PaymentMethod1_0

    scaled_data = scaler.transform([telecom_data])
    pred = model.predict(scaled_data)[0]
    return {'predict': int(pred)}





