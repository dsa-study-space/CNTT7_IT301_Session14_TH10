"""Nghiên cứu mở rộng: theo dõi sự thay đổi kích thước (sys.getsizeof) của dict trong CPython."""
import sys


def main():
    d = {}
    prev_size = sys.getsizeof(d)
    print(f"Số khóa: 0 | getsizeof: {prev_size} bytes")
    for i in range(1, 201):
        d[i] = i
        curr_size = sys.getsizeof(d)
        if curr_size != prev_size:
            print(f"Số khóa: {i} | getsizeof: {prev_size} -> {curr_size} bytes")
            prev_size = curr_size


if __name__ == "__main__":
    main()
