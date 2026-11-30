import sys, json, base64, struct, time, urllib.request, urllib.error

KEY = open('/home/user/Ai_frontiers_insta_auto/.gkey').read().strip()

def call_tts(text, voice, model):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={KEY}"
    body = {
        "contents": [{"parts": [{"text": text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}
        }
    }
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read())
    part = data["candidates"][0]["content"]["parts"][0]["inlineData"]
    raw = base64.b64decode(part["data"])
    mime = part.get("mimeType", "")
    return raw, mime

def pcm_to_wav(pcm, rate=24000, channels=1, sampwidth=2):
    byte_rate = rate * channels * sampwidth
    block_align = channels * sampwidth
    header = b'RIFF' + struct.pack('<I', 36 + len(pcm)) + b'WAVE'
    header += b'fmt ' + struct.pack('<IHHIIHH', 16, 1, channels, rate, byte_rate, block_align, sampwidth * 8)
    header += b'data' + struct.pack('<I', len(pcm))
    return header + pcm

def extract_wav_data_chunk(raw):
    # raw is a RIFF/WAVE container; walk chunks and return (fmt_params, data_bytes)
    assert raw[0:4] == b'RIFF' and raw[8:12] == b'WAVE', "not a RIFF/WAVE"
    pos = 12
    fmt = None
    data = None
    while pos < len(raw) - 8:
        cid = raw[pos:pos+4]
        (csize,) = struct.unpack('<I', raw[pos+4:pos+8])
        cstart = pos + 8
        cend = cstart + csize
        if cid == b'fmt ':
            fmt = raw[cstart:cend]
        elif cid == b'data':
            data = raw[cstart:cend]
        pos = cend + (csize % 2)  # chunks are word-aligned
    return fmt, data

def get_clean_pcm(raw, mime):
    if raw[0:4] == b'RIFF':
        fmt, data = extract_wav_data_chunk(raw)
        if data and data[0:4] == b'RIFF':
            _, data2 = extract_wav_data_chunk(data)
            if data2:
                data = data2
        return data
    else:
        # raw PCM, mime like audio/L16;rate=24000
        return raw

def gen_scene(scene_num, text, voice, outpath, models):
    last_err = None
    for model in models:
        try:
            raw, mime = call_tts(text, voice, model)
            pcm = get_clean_pcm(raw, mime)
            rate = 24000
            if 'rate=' in mime:
                try:
                    rate = int(mime.split('rate=')[1].split(';')[0])
                except Exception:
                    pass
            wav = pcm_to_wav(pcm, rate=rate)
            with open(outpath, 'wb') as f:
                f.write(wav)
            print(f"scene {scene_num}: OK model={model} voice={voice} bytes={len(wav)}")
            return True
        except urllib.error.HTTPError as e:
            last_err = f"HTTP {e.code}: {e.read()[:300]}"
            print(f"scene {scene_num}: FAIL model={model} voice={voice}: {last_err}")
        except Exception as e:
            last_err = str(e)
            print(f"scene {scene_num}: FAIL model={model} voice={voice}: {last_err}")
    print(f"scene {scene_num}: ALL MODELS FAILED: {last_err}")
    return False

if __name__ == '__main__':
    lines = json.load(open(sys.argv[1]))
    outdir = sys.argv[2]
    models = ["gemini-3.8-flash-tts", "gemini-2.5-flash-preview-tts"]
    for i, ln in enumerate(lines):
        outpath = f"{outdir}/scene{ln['scene']}.wav"
        ok = gen_scene(ln['scene'], ln['text'], ln['voice'], outpath, models)
        if not ok:
            print(f"RETRY scene {ln['scene']} after 40s wait")
            time.sleep(40)
            ok = gen_scene(ln['scene'], ln['text'], ln['voice'], outpath, models)
            if not ok:
                print(f"SCENE {ln['scene']} PERMANENTLY FAILED")
        if i < len(lines) - 1:
            time.sleep(25)
