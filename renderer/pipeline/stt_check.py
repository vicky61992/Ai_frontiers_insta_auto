import sys, json, base64, time, urllib.request, urllib.error

KEY = open('/home/user/Ai_frontiers_insta_auto/.gkey').read().strip()

def transcribe(wav_path, retries=3):
    audio_b64 = base64.b64encode(open(wav_path, 'rb').read()).decode()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent?key={KEY}"
    body = {
        "contents": [{"parts": [
            {"text": "Transcribe this Hindi/Hinglish audio exactly as spoken. Output ONLY the plain transcript text, no commentary, no translation."},
            {"inlineData": {"mimeType": "audio/wav", "data": audio_b64}}
        ]}]
    }
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.loads(resp.read())
            return data["candidates"][0]["content"]["parts"][0]["text"].strip()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < retries - 1:
                print(f"  retry after 60s ({e.code})")
                time.sleep(60)
                continue
            raise

if __name__ == '__main__':
    wav_path = sys.argv[1]
    print(transcribe(wav_path))
