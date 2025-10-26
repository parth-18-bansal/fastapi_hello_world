from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def hello():
    return {'message':"helloworld"}

@app.get('/about')
def about():
    return {'message': "this is hello world"}

# import the fast api library
# create the fastapi object
# define the endpoint
# run the server: uvicorn main:app --reload