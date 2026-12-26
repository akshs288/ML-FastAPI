import pandas as pd
import pickle

def model_func():
    with open("models/model.pkl","rb") as f:
        p = pickle.load(f)
        return p
model = model_func()

def main_predict(user_inp:dict):
    df = pd.DataFrame(user_inp)

    output = model.predict(df)[0]
    return output