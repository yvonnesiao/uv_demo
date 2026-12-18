from fastapi import FastAPI
from app.api.routers import songs,users

app = FastAPI()

app.include_router(songs.router)
app.include_router(users.router)


@app.get("/")
async def root():
    """
    應用程式的跟目錄端點，回傳歡迎訊息。
    """   
    return{"message":"Hello Music Recommendation System!"}

@app.get("/songs/{song_id}")
async def get_song(song_id: int):
    return {"song_id": song_id}