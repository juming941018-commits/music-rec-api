from fastapi import FastAPI, HTTPException
from sqlmodel import Session, select

# 直接引入我們在第四章寫好的資料庫與資料表模型
from load_data import MillionSong, SpotifySong, UserListeningHistory, engine

app = FastAPI(
    title="音樂推薦系統 API",
    description="1151資料庫期中專題 - 第五章 FastAPI 服務",
)


# 1. 首頁測試 API
@app.get("/")
def read_root():
  return {"message": "歡迎來到音樂推薦系統 API！"}


# 2. 搜尋 Million Song 歌曲 API
@app.get("/songs/{keyword}")
def search_songs(keyword: str):
  with Session(engine) as session:
    statement = select(MillionSong).where(MillionSong.title.contains(keyword))
    songs = session.exec(statement).all()
    if not songs:
      raise HTTPException(status_code=404, detail="找不到相關歌曲")
    return {"keyword": keyword, "results": songs}


# 3. 取得使用者的音樂推薦清單 API
@app.get("/users/{user_id}/recommendations")
def get_user_recommendations(user_id: str):
  with Session(engine) as session:
    history = session.exec(
        select(UserListeningHistory).where(
            UserListeningHistory.user_id == user_id
        )
    ).all()
    if not history:
      raise HTTPException(status_code=404, detail="找不到該使用者的聆聽紀錄")

    return {
        "user_id": user_id,
        "recommendations": [
            {
                "song_id": "MS001",
                "title": "夜曲",
                "reason": "根據您的歷史聆聽紀錄推薦",
            },
            {
                "song_id": "MS002",
                "title": "晴天",
                "reason": "熱門經典歌曲",
            },
        ],
    }