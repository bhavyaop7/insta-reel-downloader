from flask import Flask, request, jsonify
from flask_cors import CORS
import yt_dlp

app = Flask(__name__)
CORS(app)

@app.route("/api/download", methods=["POST"])
def download():
    data = request.get_json()
    url = data.get("reelUrl")

    if not url or "instagram.com/reel/" not in url:
        return jsonify(success=False, message="Invalid Instagram Reel URL")

    try:
        ydl_opts = {
            "quiet": True,
            "skip_download": True,
            "forcejson": True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(url, download=False)
            formats = info_dict.get("formats", [])

            best_video = max(formats, key=lambda f: f.get("height", 0))
            video_url = best_video.get("url", "")

            return jsonify(success=True, videoUrl=video_url)
    except Exception as e:
        return jsonify(success=False, message=str(e))

if __name__ == "__main__":
    app.run(debug=True)
