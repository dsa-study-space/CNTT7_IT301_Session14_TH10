"""Phát hiện hồ sơ bồi thường bảo hiểm sức khỏe nộp trùng cho Bảo Việt: bản cũ chậm và bản mới."""
import timeit


def make_claims():
    """Có sẵn. Hồ sơ mẫu: (mã hồ sơ, CCCD, ngày khám, số tiền)."""
    return [("HS0001", "001203004567", "2026-11-02", 1250000), ("HS0002", "079204001234", "2026-11-02", 800000),
            ("HS0003", "001203004567", "2026-11-02", 1250000), ("HS0004", "001203004567", "2026-11-03", 1250000),
            ("HS0005", "079204001234", "2026-11-02", 800000), ("HS0006", "001203004567", "2026-11-02", 1250000)]


def duplicates_slow(claims):
    """Có sẵn. Bản cũ: list (mã hồ sơ trùng, mã hồ sơ gốc) theo thứ tự hồ sơ trùng; hai hồ sơ trùng khi cùng
    CCCD, ngày khám, số tiền; hồ sơ gốc là hồ sơ đầu tiên có cùng bộ ba."""
    result = []
    for j in range(len(claims)):
        for i in range(j):
            if claims[i][1:] == claims[j][1:]:
                result.append((claims[j][0], claims[i][0]))
                break
    return result


def duplicates_fast(claims):
    """Bản mới: cùng kết quả với duplicates_slow, mỗi hồ sơ tra một lần."""
    seen = {}
    result = []
    for code, cccd, date_str, amount in claims:
        key = (cccd, date_str, amount)
        if key in seen:
            result.append((code, seen[key]))
        else:
            seen[key] = code
    return result


def add_claim(claims, text):
    """Thêm hồ sơ từ "CCCD;ngày;số tiền"; trả mã hồ sơ mới (HS và 4 chữ số, tăng dần)."""
    parts = [p.strip() for p in text.split(";")]
    if len(parts) != 3:
        raise ValueError("Hồ sơ phải có dạng CCCD;ngày;số tiền")
    cccd, date_str, amount_str = parts
    if len(cccd) != 12 or not cccd.isdigit():
        raise ValueError("CCCD phải gồm 12 chữ số")
    date_parts = date_str.split("-")
    if (
        len(date_parts) != 3
        or len(date_parts[0]) != 4
        or len(date_parts[1]) != 2
        or len(date_parts[2]) != 2
        or not all(p.isdigit() for p in date_parts)
        or not (1 <= int(date_parts[1]) <= 12)
        or not (1 <= int(date_parts[2]) <= 31)
    ):
        raise ValueError("Ngày khám phải có dạng YYYY-MM-DD")
    if not amount_str.isdigit() or int(amount_str) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    code = f"HS{len(claims) + 1:04d}"
    claims.append((code, cccd, date_str, int(amount_str)))
    return code


def workload(n):
    """Có sẵn. n hồ sơ, khoảng một phần mười là hồ sơ trùng."""
    return [("HS%06d" % i, "0012030%05d" % (i % (n - n // 10)), "2026-11-02", 500000) for i in range(n)]


def benchmark(sizes):
    """Mỗi n: (n, ms bản cũ, ms bản mới)."""
    results = []
    for n in sizes:
        data = workload(n)
        t_slow = timeit.timeit(lambda: duplicates_slow(data), number=1) * 1000
        t_fast = timeit.timeit(lambda: duplicates_fast(data), number=1) * 1000
        results.append((n, t_slow, t_fast))
    return results
