from fastapi import APIRouter
import joblib
from database.schema import StudentSchema


student_router = APIRouter(prefix='/student', tags=['Student Predict'])

model = joblib.load('model.pkl')
scaler = joblib.load('scaler.pkl')

gender_list = ['male']
race_list = ['B', 'C', 'D', 'E']
parental_level_list = ["bachelor's degree", 'high school', "master's degree", 'some college', 'some high school']
lunch_list = ['standard']
test_list = ['none']

@student_router.post('/predict/')
async def predict(student: StudentSchema):
    student_dict = student.dict()

    new_gender = student_dict.pop('gender')
    gender1or_0 = [
        1 if  new_gender == i else 0 for i in gender_list
    ]

    new_race = student_dict.pop('race_ethnicity')

    race1or_0 = [
        1 if new_race == i else 0 for i in race_list
    ]

    new_parental = student_dict.pop('parental_education')
    parent1_0 = [
        1 if new_race == i else 0 for i in parental_level_list

    ]

    new_lunch = student_dict.pop('lunch')

    lunch1_0 = [
        1 if new_lunch == i else 0 for i in lunch_list
    ]

    new_test = student_dict.pop('test_preparation')

    test1_0 = [
        1 if new_test == i else 0 for i in test_list
    ]

    features = list(student_dict.values()) + gender1or_0 + race1or_0 + parent1_0 + lunch1_0 + test1_0

    scaled_data = scaler.transform([features])
    print(model.predict(scaled_data))
    pred = model.predict(scaled_data)[0]
    return {'predict': round(pred, 2)}
