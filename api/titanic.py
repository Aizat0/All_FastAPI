from fastapi import APIRouter
import joblib
from database.schema import TitanicSchema

model = joblib.load('model (2).pkl')
scaler = joblib.load('scaler (2).pkl')

titanic_router = APIRouter(prefix='/titanic', tags=['Titanic Predict'])

embarked_list = ['Q', 'S']
sex_list = ['female']

@titanic_router.post('/predict/', response_model=dict)
async def predict_titanic(titanic: TitanicSchema):
    titanic_dict = titanic.dict()

    sex = titanic_dict.pop('Sex')
    sex1_0 = [1 if sex == i else 0 for i in sex_list]

    embarked = titanic_dict.pop('Embarked')
    embarked1_0 = [
        1 if embarked == i else 0 for i in embarked_list
    ]

    titanic_data = list(titanic_dict.values()) + sex1_0 + embarked1_0


    scaled_data = scaler.transform([titanic_data])
    pred = model.predict(scaled_data)[0]
    final_pred = 'Survivor' if pred == 1 else 'Not a survivor'
    return {"Answer": final_pred}

