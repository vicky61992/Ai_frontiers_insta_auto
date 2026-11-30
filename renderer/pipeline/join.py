import json, struct, sys

def read_wav(path):
    raw = open(path, 'rb').read()
    assert raw[0:4] == b'RIFF' and raw[8:12] == b'WAVE'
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
        pos = cend + (csize % 2)
    (audioformat, channels, rate, byterate, blockalign, bits) = struct.unpack('<HHIIHH', fmt[:16])
    return channels, rate, bits, data

def write_wav(path, channels, rate, bits, pcm):
    sampwidth = bits // 8
    byte_rate = rate * channels * sampwidth
    block_align = channels * sampwidth
    header = b'RIFF' + struct.pack('<I', 36 + len(pcm)) + b'WAVE'
    header += b'fmt ' + struct.pack('<IHHIIHH', 16, 1, channels, rate, byte_rate, block_align, bits)
    header += b'data' + struct.pack('<I', len(pcm))
    open(path, 'wb').write(header + pcm)

def fade(pcm, rate, bits, ms, direction):
    sampwidth = bits // 8
    n = int(rate * ms / 1000) * sampwidth
    n = min(n, len(pcm) - (len(pcm) % sampwidth))
    out = bytearray(pcm)
    nsamp = n // sampwidth
    for i in range(nsamp):
        idx = i if direction == 'in' else nsamp - 1 - i
        frac = i / max(1, nsamp - 1)
        pos = (idx if direction == 'in' else len(pcm)//sampwidth - nsamp + idx) * sampwidth
        if pos + 2 > len(out):
            continue
        val = struct.unpack('<h', out[pos:pos+2])[0]
        val = int(val * frac)
        struct.pack_into('<h', out, pos, max(-32768, min(32767, val)))
    return bytes(out)

if __name__ == '__main__':
    lines = json.load(open(sys.argv[1]))
    indir = sys.argv[2]
    outwav = sys.argv[3]
    cuts_out = sys.argv[4]

    channels, rate, bits, _ = read_wav(f"{indir}/scene{lines[0]['scene']}.wav")
    gap_samples = int(rate * 0.4)
    gap_pcm = b'\x00\x00' * gap_samples * channels

    combined = bytearray()
    cuts = []
    t = 0.0
    for ln in lines:
        c, r, b, pcm = read_wav(f"{indir}/scene{ln['scene']}.wav")
        assert r == rate and b == bits and c == channels, f"format mismatch scene {ln['scene']}"
        pcm = fade(pcm, rate, bits, 15, 'in')
        pcm = fade(pcm, rate, bits, 15, 'out')
        dur = len(pcm) / (rate * channels * (bits // 8))
        cuts.append({"scene": ln['scene'], "start": round(t, 3), "end": round(t + dur, 3),
                      "speaker": ln['speaker'], "caption": ln['caption']})
        combined += pcm
        t += dur
        if ln is not lines[-1]:
            combined += gap_pcm
            t += 0.4

    write_wav(outwav, channels, rate, bits, bytes(combined))
    json.dump({"total_duration": round(t, 3), "scenes": cuts}, open(cuts_out, 'w'), indent=2)
    print("total duration:", round(t, 3))
