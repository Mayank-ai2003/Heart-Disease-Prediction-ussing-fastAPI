from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.schema import HeartInput
from app.predictor import predict_heart

app = FastAPI(
    title="Heart Prediction API",
    desciption="ML-powered Heart risk prediction system",
    version="1.0"
)

@app.get('/home')
def home():
    return {"message" : "Heart prediction API is running....."}

@app.post('/predict')
def predict(input_data: HeartInput):

    result = predict_heart(input_data.dict())
    return JSONResponse(status_code=200, content=result)


# Diabetes_api_ONNX -----> integrated terminal then run/
# uvicorn app.main:app --reload

# file_name ---> testing1 - 1.ipynb



# from fastapi import FastAPI
# from fastapi.responses import JSONResponse
# from app.schema import HeartInput
# from app.predictor import predict_heart

# app = FastAPI(
#     title="Heart Disease Prediction API",
#     description="ML-powered heart disease risk prediction system",
#     version="1.0"
# )

# @app.get("/")
# def home():
#     return {"message": "Heart Disease API Running 🚀"}

# @app.post("/predict")
# def predict(data: HeartInput):
#     result = predict_heart(data.dict())
#     return JSONResponse(status_code=200, content=result)