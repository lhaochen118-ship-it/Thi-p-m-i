#!/usr/bin/env python3
"""Tạo thiệp riêng cho từng khách.

Ghi mỗi tên một dòng vào khach.txt (ví dụ: Thầy Minh), rồi chạy:
    python3 tao-thiep.py
Mỗi khách có một file moi-<ten>.html cạnh index.html, ghi sẵn tên người nhận.
Danh sách file nằm trong danh-sach-thiep.txt. Sửa index.html hoặc config.js thì chạy lại.
"""
import pathlib, re, unicodedata, json

root = pathlib.Path(__file__).parent
names = [l.strip() for l in (root / "khach.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
page = (root / "index.html").read_text(encoding="utf-8")
anchor = '<script src="config.js"></script>'
assert anchor in page

for old in root.glob("moi-*.html"):
    old.unlink()

def slug(s):
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "khach"

lines, used = [], set()
for n in names:
    base = slug(n); f = base; i = 2
    while f in used:
        f = f"{base}-{i}"; i += 1
    used.add(f)
    inject = "<script>window.GUEST = " + json.dumps(n, ensure_ascii=False).replace("</", "<\\/") + ";</script>\n" + anchor
    (root / f"moi-{f}.html").write_text(page.replace(anchor, inject), encoding="utf-8")
    lines.append(f"{n}\tmoi-{f}.html")

(root / "danh-sach-thiep.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Đã tạo {len(lines)} thiệp. Xem danh-sach-thiep.txt")
