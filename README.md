# Vietnamese Academic Writing (`vietnamese-academic-writing`)

Agent skill viết, biên tập, **khai thác sâu đa tài liệu nguồn (có bộ nhớ đệm chống đọc lặp)** và phản biện văn phong nghiên cứu khoa học tiếng Việt theo chuẩn **Agent Skills** (Progressive Disclosure), phát triển qua 9 thế hệ kiểm thử ẩn danh (`v1.0.0 → v9.1.0`).

## Cách dùng nhanh (không cần nhớ lệnh kỹ thuật)

1. **Nhờ Agent cài 1 lần:** Dán link repo này và nhắn: *"Tải và cài skill `vietnamese-academic-writing` từ repo này (giữ `SKILL.md`, `scripts/`, `agents/`, `corpus/`, `editorial/`, `evals/`, `examples/`, `references/`)."*
2. **Dùng hằng ngày bằng câu tự nhiên:** Chỉ cần đính kèm file/thư mục tài liệu hoặc dán bản nháp rồi nhắn:
   - *"Dùng skill `vietnamese-academic-writing` hoàn thiện mục 2.2 giúp mình"*
   - *"Dùng skill `vietnamese-academic-writing` viết tiểu mục 2.3 từ thư mục tài liệu này"*
   - *"Dùng skill `vietnamese-academic-writing` chỉ sửa nhẹ câu chữ đoạn này, không thêm ý"*
   Skill tự nhận diện khi nào cần chạy bộ nhớ đệm `.source-cache/` chống đọc lặp, tự chia mục dài (> 8 đoạn) để không làm rơi chú thích, và đánh dấu `[Gợi ý bổ sung tư liệu: ...]` cho phần thiếu chứng cứ thay vì tự bịa.

## Hai chế độ làm việc (tối ưu ngữ cảnh & token)

- **Chế độ A · Biên tập / viết từ dữ kiện ngắn:** Chạy thẳng lõi `v8.2.0` (chỉ mở `SKILL.md` + `corpus/approved-sentences.md`), không nạp module đọc tài liệu để giữ tối đa độ tự nhiên và kỷ luật chứng cứ.
- **Chế độ B · Khai thác sâu tài liệu dài / nhiều nguồn (`.docx`, `.pdf`, `.txt`, `.md`):** Tự kích hoạt `references/source-mining.md` + `scripts/source_index.py` với bộ nhớ đệm `.source-cache/`:
  - Đọc trọn `.docx` gồm **đoạn văn, bảng biểu và toàn bộ footnotes/endnotes** bằng Python chuẩn (không cần cài thư viện ngoài).
  - Băm **SHA-256** để bỏ qua tệp không đổi; theo dõi khoảng đã đọc/chưa đọc (`read_ranges` / `unread_ranges`).
  - Lưu **Phiếu khai thác 5 trục cô đọng** (`save-note`, mục tiêu ≤ 30–35% dung lượng gốc; trên `2.2. Kinh tế.docx` 38.829 ký tự rút còn 966 bytes = **tiết kiệm ~97,5% dung lượng nạp lại** ở các lượt sau) và chọn lọc đúng nguồn cần dùng (`show-notes S1 S3`, `--brief`).
  - Tự kiểm **100% trích dẫn nguyên văn** với `verify-quotes`.

## Cấu trúc kho lưu trữ

```text
.
├── SKILL.md                   # Hướng dẫn lõi (v9.1.0 — Progressive Disclosure + Auto-Pilot lệnh ngắn)
├── scripts/
│   └── source_index.py        # Lập chỉ mục SHA-256, đọc .docx/bảng/footnote, cache phiếu & verify-quotes
├── agents/                    # Cấu hình nhận diện skill (Codex / OpenAI)
├── corpus/                    # 36 đoạn mẫu chuẩn + 15 câu mẫu trích nguyên văn theo chức năng
├── editorial/                 # Hồ sơ quyết định biên tập E01 & quy trình cập nhật (E02, E03...)
├── references/                # source-mining.md, 12-tang.md, argument.md, voice.md, review.md...
├── examples/                  # Cặp ví dụ trước/sau và chuyển đổi đa ngành
├── evals/                     # Bộ tình huống kiểm thử & 2 thang chấm độc lập
├── analysis/                  # Phân tích 12 tầng & tài liệu tách chuyên ngành ASEAN
├── history/                   # Lịch sử báo cáo, CSV điểm và dữ liệu kiểm thử ẩn danh v2–v9 + Holdout
├── releases/                  # Gói phát hành .zip từ v1.0.0 đến v9.1.0
├── CHANGELOG.md
└── README.md
```

## Kết quả kiểm thử ẩn danh

### 1. Kiểm thử đào sâu đa tài liệu (`v9.0.0` vs `v8.2.0` vs Không skill — 4 tệp thật gồm `.docx` có bảng + 5 footnotes)

| Thang đo (2 giám khảo ẩn danh, 0–10) | Không skill | v8.2.0 | **v9.0.0** |
|---|---:|---:|---:|
| Thang 1 · Văn phong học thuật | 5,00 | 6,00 | **7,00 (#1)** |
| Thang 2 · Khoa học & kỷ luật chứng cứ | 9,00 | 9,50 | **10,00 (#1)** |
| Thang 3 · Độ sâu khai thác & Truy vết nguồn | 9,00 | 8,50 | **10,00 (#1)** |

Chi tiết tại [`history/kiem-thu-v9/so-sanh.md`](history/kiem-thu-v9/so-sanh.md).

### 2. Kiểm chứng Holdout viết/biên tập 100% mới (`H01–H12`, 192 lượt chấm ẩn danh — Chế độ A)

| Phiên bản | Thang 1 · Văn phong chuẩn (0–10) | Thang 2 · Chất lượng khoa học (0–10) | Đối đầu với lõi `v8.2/v9` (VP / KH) |
|---|---:|---:|---|
| **Lõi `v8.2.0 / v9.0.0`** | **8,625 (#1)** | **9,875 (#1)** | **10/12 đề đạt 10/10 Khoa học** |
| v7.0.0 | 7,708 (#2) | 9,375 (#4) | Thua: 8–1–3 VP · 7–4–1 KH |
| Không dùng skill | 7,417 (#3) | 9,417 (#3) | Thua: 8–1–3 VP · 5–7–0 KH |
| v4.0.1 | 7,125 (#4) | 9,667 (#2) | Thua: 9–2–1 VP · 4–7–1 KH |

Chi tiết tại [`history/kiem-thu-holdout-v8/so-sanh.md`](history/kiem-thu-holdout-v8/so-sanh.md) và [`history/kiem-thu-v8/so-sanh.md`](history/kiem-thu-v8/so-sanh.md).

## Cài đặt nhanh (cho Agent hoặc người dùng)

- **Nhờ Agent cài tự động:** Dán link repo này và nhắn Agent: *"Cài skill `vietnamese-academic-writing` từ repo này vào thư mục skills (giữ `SKILL.md`, `scripts/`, `agents/`, `corpus/`, `editorial/`, `evals/`, `examples/`, `references/`)."*
- **Cài thủ công vào Codex:**
  ```bash
  git clone https://github.com/nguyenhuynhdt37/vietnamese-academic-writing.git ~/.codex/skills/vietnamese-academic-writing
  ```
- **Hoặc tải trực tiếp gói cài sẵn:** [`releases/vietnamese-academic-writing-v9.1.zip`](releases/vietnamese-academic-writing-v9.1.zip) (upload trực tiếp làm Claude Skill hoặc giải nén vào `~/.codex/skills/`).
