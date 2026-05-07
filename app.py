from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Sales Forecast API is Running 🚀"}

@app.get("/predict")
def predict():
    return {
        "model": "XGBoost",
        "forecast": "Next 8 weeks sales prediction generated successfully"
    }