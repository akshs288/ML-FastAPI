from fastapi import FastAPI
from fastapi.responses import JSONResponse
from models.sep_ml_model import main_predict
from pydantic_model.file import data_validate

# Firstly creating predict endpoint
app = FastAPI()   # Fastapi object created

@app.get('/')
def home():
    return {"message":"This is the Home Page of Insurance Predictor"}

@app.get('/health')
def health_check():
    return {
        "status":"Ok"
    }

@app.post("/predict")
def predict(data:data_validate):

    new_df = {
        'bmi':data.bmi,
        'age_group':data.age_group,
        'lifestyle_risk':data.lifestyle_risk,
        'city_tier':data.city_tier,
        'income_lpa':data.income_lpa,
        'occupation':data.occupation
    }
    
    try:
        prediction_model = main_predict([new_df])
        return JSONResponse(status_code=200,content={"message":prediction_model})
    
    except Exception as e:
        return JSONResponse(status_code=500,context = str(e))
    