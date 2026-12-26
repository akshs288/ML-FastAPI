from pydantic import BaseModel,Field,computed_field,field_validator
from typing import Annotated,Literal
from config.cities import tier_1_cities,tier_2_cities


class data_validate(BaseModel):
    age:Annotated[int,Field(...,gt = 0,le=115,description="Age of Person",examples=[35,28],strict=True)]
    weight:Annotated[float,Field(...,gt=1,le=200,description="Weight of Person",examples=[62.4,92.3],strict=True)]
    height:Annotated[float,Field(...,gt=1,le=200,description="Height of Person in feet",examples=[5.9,6.3],strict=True)]
    income_lpa:Annotated[float,Field(...,gt=1,description="Package of Person",examples=[10.3,20.45],strict=True)]
    smoker:Annotated[bool,Field(...,description="Is person Smoker or not",examples=[True,False],strict=True)]
    city:Annotated[str,Field(...,description="City of Person",examples=['Delhi','Chennai'],strict=True)]
    occupation:Annotated[Literal['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job'],Field(...,description="Occupation of Person")]
    
    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight/(self.height ** 2)

    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if (self.smoker) and (self.bmi>30):
            return "High"
        
        elif (self.smoker) and (self.bmi>27):
            return "Medium"

        else:
            return "low"
    
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        return "senior"

    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3

    @field_validator('city')
    @classmethod
    def normalize_city(cls, v: str) -> str:
        v = v.strip().title()
        return v
