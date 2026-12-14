"""Đo thời gian thực thi của move_all_to_backup bằng timeit (Phần C, Session 10).

Chạy: python do_thoi_gian.py
"""
import timeit

from ai_phong_thi import move_all_to_backup
from phong_thi import ExamRoom


def make_room(n):
    room = ExamRoom(capacity=10, log_size=5)
    room.waiting.extend(f"HV{i:06d}" for i in range(n))
    return room


def measure(n, repeats=3):
    times = []
    for _ in range(repeats):
        room = make_room(n)
        elapsed_ms = timeit.timeit(lambda: move_all_to_backup(room), number=1) * 1000
        times.append(elapsed_ms)
    return min(times)


def main():
    sizes = [25_000, 50_000, 100_000]
    prev = None
    print(f"{'n':>10} | {'Thời gian (ms)':>15} | {'Tỉ lệ':>8}")
    print("-" * 40)
    for n in sizes:
        ms = measure(n)
        ratio = "-" if prev is None else f"{ms / prev:.2f}x"
        print(f"{n:>10,} | {ms:>15.2f} | {ratio:>8}")
        prev = ms


if __name__ == "__main__":
    main()
