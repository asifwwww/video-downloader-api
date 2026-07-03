from fastapi import FastAPI, Depends, Query
from auth import verify_api_key
from downloader import get_video_info, get_download_url

app = FastAPI()

@app.get("/api/info")
def video_info(url: str = Query(...), key: str = Depends(verify_api_key)):
    return get_video_info(url)

@app.get("/api/download/video")
def download_video(url: str, format_id: str, key: str = Depends(verify_api_key)):
    direct_url = get_download_url(url, format_id)
    return {"download_url": direct_url}

@app.get("/api/download/audio")
def download_audio(url: str, key: str = Depends(verify_api_key)):
    direct_url = get_download_url(url, "bestaudio")
    return {"download_url": direct_url}

@app.get("/api/download/thumbnail")
def download_thumbnail(url: str, key: str = Depends(verify_api_key)):
    info = get_video_info(url)
    return {"thumbnail_url": info["thumbnail"]}
