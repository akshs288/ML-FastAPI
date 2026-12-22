from fastapi import FastAPI
from pydantic import BaseModel,Field
import pandas as pd
import pickle

# Firstly creating predict endpoint
app = FastAPI()   # Fastapi object created

with open("model.pkl") as f:
    ml_model = pickle.load(f)




