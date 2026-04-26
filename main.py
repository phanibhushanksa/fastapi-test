import datetime

from fastapi import FastAPI

app = FastAPI()


@app.get("/greeting")
def greeting(name: str = "World"):
    return {"message": f"Hello, {name}!"}


@app.get("/timezone")
def timezone():
    now = datetime.datetime.now().astimezone()
    tz = now.tzinfo
    tz_name = str(tz)
    utc_offset = now.strftime("%z")
    # Format offset as +HH:MM or -HH:MM
    if utc_offset:
        utc_offset = f"{utc_offset[:3]}:{utc_offset[3:]}"
    return {"timezone": tz_name, "utc_offset": utc_offset}
