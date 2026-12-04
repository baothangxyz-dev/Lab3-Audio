
import array
from task_2 import read_wav, fade


def check_file(path):
    data, rate = read_wav(path)

    assert len(data) == 88200
    assert rate == 44100
    assert min(data) >= -32768
    assert max(data) <= 32767

    print(f"[PASS] {path}: WAV format and sample range")


def main():
    original, rate = read_wav("output/input.wav")
    original_copy = array.array("h", original)

    # Test 0.5 seconds
    result_05 = fade(original, rate, 0.5)

    assert result_05[0] == 0
    assert result_05[-1] == 0

    M = int(rate * 0.5)

    assert result_05[M:len(result_05)-M] == original[M:len(original)-M]

    print("[PASS] Fade 0.5 seconds")

    # Test 1.0 seconds
    result_10 = fade(original, rate, 1.0)

    assert result_10[0] == 0
    assert result_10[-1] == 0

    print("[PASS] Fade 1.0 seconds")

    # Check original data was not modified
    assert original == original_copy

    print("[PASS] Original audio unchanged")

    # Check output files
    check_file("output/fade_0_5.wav")
    check_file("output/fade_1_0.wav")

    print("\nALL TESTS PASSED")


if __name__ == "__main__":
    main()
