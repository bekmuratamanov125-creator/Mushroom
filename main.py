from fastapi import FastAPI
import joblib
import uvicorn
from pydantic import BaseModel

mushroom_app = FastAPI()

model = joblib.load('random_model.pkl')
scaler = joblib.load('scaler (1).pkl')


class MushroomSchema(BaseModel):
    cap_shape: str
    cap_surface: str
    cap_color: str
    bruises: str
    odor: str


@mushroom_app.post('/predict/')
async def predict(mushroom: MushroomSchema):
    data = mushroom.dict()

    shape = data['shape']
    shape_features = [
        1 if shape == 'x' else 0,
        1 if shape == 'b' else 0,
        1 if shape == 's' else 0
    ]

    surface = data['surface']
    surface_features = [
        1 if surface == 's' else 0,
        1 if surface == 'y' else 0,
        1 if surface == 'f' else 0
    ]

    color = data['color']
    color_features = [
        1 if color == 'n' else 0,
        1 if color == 'y' else 0,
        1 if color == 'w' else 0
    ]

    bruises = [1 if data['bruises'] == 't' else 0]

    odor = [
        1 if data['odor'] == 'p' else 0,
        1 if data['odor'] == 'a' else 0,
        1 if data['odor'] == 'l' else 0
    ]

    final_features = (
        shape_features +
        surface_features +
        color_features +
        bruises +
        odor
    )

    pred = model.predict([final_features])[0]

    return {
        "poisonous": bool(pred)
    }


if __name__ == '__main__':
    uvicorn.run(mushroom_app, host='127.0.0.1', port=8000)