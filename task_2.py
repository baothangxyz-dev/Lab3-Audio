
import wave
import array
import os


# Read WAV file
def read_wav(path):
    with wave.open(path, "rb") as w:
        assert w.getnchannels() == 1, "Mono file required"
        assert w.getsampwidth() == 2, "16-bit file required"

        rate = w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))

    return data, rate


# Write WAV file
def write_wav(path, data, rate):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(data.tobytes())


# Limit sample value
def clamp(v):
    return max(-32768, min(32767, v))


# Variant 2: Fade in / Fade out
def fade(data, rate, fade_seconds=0.5):

    if fade_seconds <= 0:
        raise ValueError("fade_seconds must be positive")

    out = array.array("h", data)

    M = int(rate * fade_seconds)

    if M == 0:
        raise ValueError("Fade duration is too short")

    if 2 * M > len(out):
        raise ValueError("Fade duration is too long")

    # Fade in
    for i in range(M):
        out[i] = clamp(int(out[i] * i / M))

    # Fade out
    for i in range(M):
        j = len(out) - 1 - i
        out[j] = clamp(int(out[j] * i / M))

    return out


# Main program
def main():

    print("=== VARIANT 2: FADE IN / FADE OUT ===")

    data, rate = read_wav("output/input.wav")

    print("Original samples:", len(data))
    print("Sample rate:", rate)

    # Test 1: 0.5 seconds
    result_05 = fade(data, rate, 0.5)
    write_wav("output/fade_0_5.wav", result_05, rate)

    print("1. fade_0_5.wav created")

    # Test 2: 1.0 seconds
    result_10 = fade(data, rate, 1.0)
    write_wav("output/fade_1_0.wav", result_10, rate)

    print("2. fade_1_0.wav created")

    print("=== VARIANT 2 COMPLETED ===")


if __name__ == "__main__":
    main()
