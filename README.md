# Vietnamese Academic Writing (`vietnamese-academic-writing`)

Agent skill viết, biên tập và phản biện văn phong nghiên cứu khoa học tiếng Việt theo chuẩn **Agent Skills** (Progressive Disclosure), được xây dựng từ phân tích 12 tầng ngữ liệu học thuật thực tế và tinh chỉnh qua 8 thế hệ kiểm thử ẩn danh (`v1.0.0 → v8.2.0`).

## Cấu trúc kho lưu trữ

```text
.
├── SKILL.md                   # Hướng dẫn lõi (v8.2.0 — Progressive Disclosure)
├── agents/                    # Cấu hình nhận diện skill (Codex / OpenAI)
├── corpus/                    # 36 đoạn mẫu chuẩn + 15 câu mẫu trích nguyên văn theo chức năng
├── editorial/                 # Hồ sơ quyết định biên tập E01 & quy trình cập nhật
├── references/                # Tài liệu chuyên sâu nạp theo nhu cầu (12 tầng, lập luận, giọng, rà soát...)
├── examples/                  # Cặp ví dụ trước/sau và chuyển đổi đa ngành
├── evals/                     # Bộ tình huống kiểm thử & 2 thang chấm độc lập
├── analysis/                  # Phân tích 12 tầng & tài liệu tách chuyên ngành ASEAN
├── history/                   # Lịch sử báo cáo, CSV điểm và dữ liệu kiểm thử ẩn danh v2–v8
├── releases/                  # Gói phát hành .zip từ v1.0.0 đến v8.2.0
├── CHANGELOG.md
└── README.md
```

## Kết quả kiểm thử ẩn danh chốt (`v8.2.0` vs `v4` · `v6` · `v7`)

Đánh giá độc lập trên **10 đề toàn diện** (4 đề nén 2 câu khó nhất A–D, 4 đề mới linh hoạt độ dài E–H, đề thực chiến ASEAN có ngữ cảnh W32–W34 I và tiểu kết xuất bản J) với **4 giám khảo ẩn danh độc lập** (2 Văn phong + 2 Khoa học, 160 lượt chấm/vòng, tổng 480 lượt chấm qua 3 vòng `v8.0 → v8.1 → v8.2`, đảo nhãn `W, X, Y, Z` riêng từng bài, hai thang tách biệt không cộng gộp):

| Phiên bản | Thang 1 · Văn phong chuẩn (0–10) | Thang 2 · Chất lượng khoa học (0–10) | Ghi chú |
|---|---:|---:|---|
| **v8.2.0** | **8,050 (#1)** | **9,500 (#1)** | Đứng đầu đồng thời cả 2 thang; bộ E–H đạt **10,00 Khoa học**, bài ASEAN có ngữ cảnh I đạt **9,50 Văn phong / 10,00 Khoa học** |
| v7.0.0 | 7,900 (#2) | 8,350 (#4) | Văn phong tốt nhưng hụt mạnh kỷ luật chứng cứ |
| v6.0.0 | 5,850 (#3) | 9,250 (#2) | Giữ dữ kiện chắc nhưng thiên về kể nối đuôi và văn dịch/hành chính |
| v4.0.1 | 5,800 (#4) | 9,100 (#3) | Ổn dữ kiện nhưng nặng khuôn nối ở đề dài và đề 2 câu nén |

Xem toàn bộ 40 đoạn, nhận xét giám khảo và tiến trình 3 vòng tinh chỉnh tại [`history/kiem-thu-v8/so-sanh.md`](history/kiem-thu-v8/so-sanh.md).

## Cài đặt

```bash
# Cài trực tiếp vào Codex
git clone https://github.com/nguyenhuynhdt37/vietnamese-academic-writing.git ~/.codex/skills/vietnamese-academic-writing
```

Hoặc giải nén gói `releases/vietnamese-academic-writing-v8.zip` vào `~/.codex/skills/`.
