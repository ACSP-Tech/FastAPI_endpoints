from fastapi import FastAPI

app = FastAPI() #instance of your APi project

#route function

@app.get("/about-us")
def greeting():
    return {"message": "our first endpoint"}


@app.get("/contact-us")
def greeting():
    return {"message": "kodecamp 5.0"}

