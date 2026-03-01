from fastapi import FastAPI
import uvicorn
from api import house, bank, diabetes, titanic, telecom, mushrooms, avocado, student


all_models_app = FastAPI()

all_models_app.include_router(house.house_router)
all_models_app.include_router(bank.bank_router)
all_models_app.include_router(diabetes.diabetes_router)
all_models_app.include_router(titanic.titanic_router)
all_models_app.include_router(telecom.telecom_router)
all_models_app.include_router(mushrooms.mushrooms_router)
all_models_app.include_router(avocado.avocado_router)
all_models_app.include_router(student.student_router)


if __name__ == '__main__':
    uvicorn.run(all_models_app, host='127.0.0.1', port=8000)