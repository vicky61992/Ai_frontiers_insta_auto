import sys, math, struct, random

def synth(duration, rate=44100):
    n = int(duration * rate)
    out = bytearray()
    # simple warm pad: a soft chord arpeggio loop, low volume
    chord = [220.0, 277.18, 329.63, 440.0]  # A3 C#4 E4 A4
    random.seed(7)
    for i in range(n):
        t = i / rate
        val = 0.0
        for k, f in enumerate(chord):
            val += math.sin(2 * math.pi * f * t + k) * (0.5 / len(chord))
        # slow amplitude swell
        swell = 0.6 + 0.4 * math.sin(2 * math.pi * t / 6.0)
        amp = 0.09 * swell
        sample = val * amp
        s16 = max(-32768, min(32767, int(sample * 32767)))
        out += struct.pack('<h', s16)
    return bytes(out), rate

def write_wav(path, rate, pcm):
    channels, bits = 1, 16
    sampwidth = bits // 8
    byte_rate = rate * channels * sampwidth
    block_align = channels * sampwidth
    header = b'RIFF' + struct.pack('<I', 36 + len(pcm)) + b'WAVE'
    header += b'fmt ' + struct.pack('<IHHIIHH', 16, 1, channels, rate, byte_rate, block_align, bits)
    header += b'data' + struct.pack('<I', len(pcm))
    open(path, 'wb').write(header + pcm)

if __name__ == '__main__':
    dur = float(sys.argv[1])
    outpath = sys.argv[2]
    pcm, rate = synth(dur)
    write_wav(outpath, rate, pcm)
    print('music written', dur, 's')
