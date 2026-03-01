from fastapi import APIRouter
import joblib
from database.schema import AvocadoSchema


model = joblib.load('model (4).pkl')
scaler = joblib.load('scaler (4).pkl')


avocado_router = APIRouter(prefix='/avocado', tags=['Avocado Predict'])

color_category_list = ['black', 'dark green', 'green', 'purple']

@avocado_router.post('/predict/', response_model=dict)
async def predict_avocado(avocado: AvocadoSchema):
    avocado_dict = avocado.dict()

    color_category = avocado_dict.pop('color_category')
    color_category1_0 = [
        1 if color_category == i else 0 for i in color_category_list
    ]

    avocado_data = list(avocado_dict.values()) + color_category1_0

    scaled_data = scaler.transform([avocado_data])
    pred = model.predict(scaled_data)[0]
    labels = {
        0: 'hard',
        1: 'pre-conditioned',
        2: 'breaking',
        3: 'firm-ripe',
        4: 'ripe',
    }
    pred_label = labels[int(pred)]
    return {'predict': pred_label}




