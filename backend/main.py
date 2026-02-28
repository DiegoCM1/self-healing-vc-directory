from fastapi import FastAPI

# Creating FastAPI instance
app = FastAPI()

@app.get("/"):
def read_root():
    return {"Hello": "Motherfuckersss"}