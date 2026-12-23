from fastapi import FastAPI
from pydantic import BaseModel,Field
import pandas as pd
from typing import Annotated,Literal
import pickle

# Firstly creating predict endpoint
app = FastAPI()   # Fastapi object created

# with open("model.pkl") as f:
#     ml_model = pickle.load(f)

with open("insurance.csv") as g:
    df = pd.read_csv(g)
    occupations = list(df['occupation'].unique())   # List of all occupations


class data_validate(BaseModel):
    age:Annotated[int,Field(...,gt = 0,le=115,description="Age of Person",examples=[35,28],strict=True)]
    weight:Annotated[float,Field(...,gt=1,le=200,description="Weight of Person",examples=[62.4,92.3],strict=True)]
    height:Annotated[float,Field(...,gt=1,le=200,description="Height of Person in feet",examples=[5.9,6.3],strict=True)]
    income_lpa:Annotated[float,Field(...,gt=1,description="Package of Person",examples=[10.3,20.45],strict=True)]
    smoker:Annotated[bool,Field(...,description="Is person Smoker or not",examples=[True,False],strict=True)]
    city:Annotated[str,Field(...,description="City of Person",examples=['Delhi','Chennai'],strict=True)]
    occupation:Annotated[Literal['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job'],Field(...,description="Occupation of Person",strict=True)]
    
