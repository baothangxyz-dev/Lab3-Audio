
import wave
import array
import math
import os


# Create output directory
os.makedirs("output", exist_ok=True)


# Read WAV file
def read_wav(path):
    """Read mono 16-bit WAV file."""
    with wave.open(path, "rb") as w:
        assert w.getnchannels() == 1, "Mono file required"
        assert w.getsampwidth() == 2, "16-bit file required"

        rate = w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))

    return data, rate


# Write WAV file
def write_wav(path, data, rate):
    """Write mono 16-bit WAV file."""
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(data.tobytes())


# Limit sample value
def clamp(v):
    """Keep sample within 16-bit range."""
    return max(-32768, min(32767, v))


# Task 1: Generate sine wave
def make_sine(path, freq=440, seconds=2, rate=44100, amp=0.5):
    """Generate a sine wave and save it as WAV."""

    data = array.array("h")

    for i in range(rate * seconds):
        sample = int(
            32767 * amp *
            math.sin(2 * math.pi * freq * i / rate)
        )

        data.append(clamp(sample))

    write_wav(path, data, rate)


# Task 2: Change volume
def change_volume(data, k):
    """Return a new array with changed volume."""

    out = array.array("h")

    for v in data:
        out.append(clamp(int(v * k)))

    return out


# Main program
def main():

    print("=== WAV AUDIO PROCESSING ===")

    # Generate original audio
    make_sine("output/input.wav")

    print("1. input.wav created")

    # Read original audio
    data, rate = read_wav("output/input.wav")

    print("2. input.wav loaded")
    print("Sample rate:", rate)
    print("Number of samples:", len(data))

    # Decrease volume
    quiet = change_volume(data, 0.5)
    write_wav("output/quiet.wav", quiet, rate)

    print("3. quiet.wav created")

    # Increase volume
    loud = change_volume(data, 1.5)
    write_wav("output/loud.wav", loud, rate)

    print("4. loud.wav created")

    print("=== TASK 1 AND TASK 2 COMPLETED ===")


if __name__ == "__main__":
    main()
