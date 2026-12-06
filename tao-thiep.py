#!/usr/bin/env python3
"""Tạo thiệp riêng cho từng khách.

Ghi mỗi tên một dòng vào khach.txt (ví dụ: Thầy Minh). Người thân thì ghi kèm xưng hô
"tên | tôi | người nhận", ví dụ: Mẹ Hoa | con | mẹ. Rồi chạy:
    python3 tao-thiep.py
Mỗi khách có một thư mục riêng, ví dụ thay-minh/index.html, nên link là
    https://lhaochen118-ship-it.github.io/nhatlong-graduation/thay-minh/
Danh sách file nằm trong danh-sach-thiep.txt. Sửa index.html hoặc config.js thì chạy lại.
"""
import pathlib, re, unicodedata, json

root = pathlib.Path(__file__).parent
rows = [[x.strip() for x in l.split("|")] for l in (root / "khach.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
page = (root / "index.html").read_text(encoding="utf-8")
anchor = '<script src="config.js?v=3"></script>'
assert anchor in page
SITE = "https://lhaochen118-ship-it.github.io/nhatlong-graduation/"
MARK = "<!-- thiep-khach -->"

# Xóa thiệp đã tạo lần trước
import shutil
for d in root.iterdir():
    f = d / "index.html"
    if d.is_dir() and f.exists() and MARK in f.read_text(encoding="utf-8"):
        shutil.rmtree(d)

def slug(s):
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "khach"

lines, used = [], set()
for row in rows:
    n = row[0]
    xung = {"toi": row[1], "ban": row[2]} if len(row) >= 3 else None
    base = slug(n)
    if base in ("assets", "index"): base = "khach-" + base
    f = base; i = 2
    while f in used:
        f = f"{base}-{i}"; i += 1
    used.add(f)
    js = "window.GUEST = " + json.dumps(n, ensure_ascii=False) + ";"
    if xung: js += " window.XUNG = " + json.dumps(xung, ensure_ascii=False) + ";"
    inject = "<script>" + js.replace("</", "<\\/") + "</script>\n" + anchor
    (root / f).mkdir(exist_ok=True)
    html = page.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + MARK + '<base href="../">', 1).replace(anchor, inject)
    if xung:  # người thân: thay sẵn mọi chữ "bạn"/"mình" mặc định trong trang
        b = xung["ban"]
        html = (html.replace("Thân mời bạn", "Thân mời " + b)
                    .replace('id="cover-guest">bạn<', 'id="cover-guest">' + b + '<')
                    .replace('id="letter-guest">Bạn<', 'id="letter-guest">' + b[:1].upper() + b[1:] + '<')
                    .replace('id="bye-guest">bạn<', 'id="bye-guest">' + b + '<'))
    (root / f / "index.html").write_text(html, encoding="utf-8")
    lines.append(f"{n}\t{SITE}{f}/")

(root / "danh-sach-thiep.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Đã tạo {len(lines)} thiệp. Xem danh-sach-thiep.txt")
