"""Đọc TXT và Markdown xuất theo mẫu PT TIN. Chỉ kiểm tra cục bộ."""
import argparse
from pathlib import Path
import re
from urllib.parse import urlsplit

BLOCKED = (
    "reuters.com", "reutersconnect.com", "apnews.com", "ap.org", "aparchive.com",
    "afp.com", "bbc.com", "bbc.co.uk", "cnn.com", "sky.com", "nbcnews.com",
    "abcnews.go.com", "scmp.com", "gettyimages.com", "gettyimages.co.uk",
)
HEAD = re.compile(r"^### Đoạn (\d+) — Kịch bản nguyên văn[ \t]*$", re.M)
SECTIONS = ("Phân tích và tư liệu", "Từ khóa tìm kiếm", "Nguồn dữ kiện")


def check(raw, report):
    issues = []
    original = re.split(r"\n(?:[ \t]*\n)+", raw.strip("\n")) if raw.strip() else []
    heads = list(HEAD.finditer(report))
    if not original:
        issues.append("Tệp gốc rỗng.")
    if [int(h[1]) for h in heads] != list(range(1, len(original)+1)):
        issues.append(f"Số hoặc thứ tự đoạn sai. Gốc {len(original)}, bản xuất {len(heads)}.")
    for i, h in enumerate(heads):
        end = heads[i+1].start() if i+1 < len(heads) else len(report)
        block = report[h.end():end]
        prefix = f"Đoạn {h[1]} — "
        quote = "\n".join(re.findall(r"^> (.*)$", block, re.M))
        if i < len(original) and quote != original[i]:
            if quote != chr(96) + original[i] + chr(96):
                issues.append(prefix + "nguyên văn khác tệp gốc.")
        markers = ["**" + s + "**" for s in SECTIONS]
        positions = [block.find(m) for m in markers]
        if -1 in positions or positions != sorted(positions) or any(block.count(m)!=1 for m in markers):
            issues.append(prefix + "thiếu, lặp hoặc đảo thứ tự mục.")
            continue
        for k, mark in enumerate(markers):
            body = block.split(mark, 1)[1].strip()
            if not body or body.startswith(("**", "##")):
                issues.append(prefix + "trống mục " + SECTIONS[k])
        keywords = block.split(markers[1], 1)[1].split(markers[2], 1)[0].strip()
        tags = [x.strip().casefold() for x in keywords.split(" · ")]
        if not 2 <= len(tags) <= 5 or not all(tags) or len(set(tags)) != len(tags):
            issues.append(prefix + "cần 2–5 cụm từ khác nhau, phân cách bằng dấu ·.")
    # Bỏ phần mã trong dòng, nơi lưu URL nguyên văn không bấm được.
    visible = re.sub(r"`[^`\n]*`", "", report)
    for n, line in enumerate(visible.splitlines(), 1):
        for url in re.findall(r"https?://[^\s<>()\]]+", line, re.I):
            try:
                host = (urlsplit(url).hostname or "").lower().rstrip(".")
            except ValueError:
                host = ""
            if not host or any(host == d or host.endswith("."+d) for d in BLOCKED):
                issues.append(f"Dòng {n} — URL sai hoặc tên miền bị loại ({host}).")
    return len(original), issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("goc", type=Path)
    parser.add_argument("phan_tich", type=Path)
    args = parser.parse_args()
    count, issues = check(*(f.read_text(encoding="utf-8-sig") for f in (args.goc, args.phan_tich)))
    print(f"Đã kiểm {count} đoạn. Phát hiện {len(issues)} lỗi theo mẫu.")
    for issue in issues:
        print("-", issue)
    print("Cần rà thủ công nguồn, hình, quyền sử dụng và nội dung từng đường dẫn.")
    raise SystemExit(1 if issues else 0)
