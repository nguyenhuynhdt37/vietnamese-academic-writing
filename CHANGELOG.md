# Lịch sử phiên bản (`vietnamese-academic-writing`)

- **v9.1.0**: Bổ sung chế độ tự động xử lý lệnh ngắn tự nhiên (*Auto-Pilot*) cho người dùng không chuyên kỹ thuật (chỉ cần nhắn *"Dùng skill vietnamese-academic-writing hoàn thiện mục 2.2"*): tự chọn Chế độ A/B, tự chia nhỏ mục dài > 8 đoạn để không rơi chú thích `[1], [2]…`, khóa không bịa dữ kiện ngoài bản nháp và tách chỗ thiếu chứng cứ thành `[Gợi ý bổ sung tư liệu: ...]`.
- **v9.0.0**: Bổ sung **Chế độ B — Khai thác sâu tài liệu & Bộ nhớ đệm chống đọc lặp** (`references/source-mining.md` + `scripts/source_index.py` chạy Python thuần cho `.docx` gồm bảng biểu & footnotes/endnotes, `.pdf`, `.txt`, `.md`). Lập chỉ mục theo SHA-256 vào `.source-cache/`, lưu phiếu khai thác 5 trục cô đọng có cảnh báo nén, `show-notes` chọn lọc nhiều nguồn + `--brief`, và `verify-quotes` kiểm trích dẫn nguyên văn tự động. Đứng #1 tuyệt đối trên cả 3 thang kiểm thử đa tài liệu (**7,00 Văn phong / 10,00 Khoa học / 10,00 Đào sâu & Truy vết**) và giữ nguyên lõi `v8.2.0` ở Chế độ A.
- **v8.2.0**: Tái thiết kế theo chuẩn Progressive Disclosure (giảm dung lượng nạp mặc định từ 65,9 KB xuống ~13 KB), tách ranh giới chống nhiễm từ vựng ASEAN sang ngành khác, đảo trục đưa nhận định lên trước dẫn chứng có điều kiện (`:` vs `; tuy nhiên,`), đặt trọng tâm cuối đoạn kết và khóa 5 nhóm lỗi thực chứng. Đạt **#1 đồng thời cả hai thang** (**8,050 Văn phong / 9,500 Khoa học**).
- **v7.0.0**: Mở rộng kho câu mẫu theo chức năng (22 câu) và chuẩn hóa thang chấm có trần điểm lỗi nặng; bộc lộ hiện tượng phình ngữ cảnh và nhiễm từ vựng kho mẫu sang ngành khác.
- **v6.0.0**: Kết hợp khung v4 + hồ sơ biên tập E01 của v5; tách lần đầu 2 bảng điểm độc lập Văn phong và Khoa học.
- **v5.0.0**: Bổ sung hệ thống `editorial/preferences.md` (hồ sơ biên tập thực tế `E01`) và quy trình cập nhật `editorial/update.md`.
- **v4.0.1**: Bổ sung 3 mô-đun `argument.md`, `voice.md`, `review.md`; dẫn đầu về văn phong trong các đợt so sánh v4–v7.
- **v3.0.1**: Bổ sung `context.md` khai thác đoạn liền trước, tạo bước nhảy rõ ở bài có ngữ cảnh.
- **v2.0.1**: Bổ sung kho 36 đoạn chuẩn từ ngữ liệu mẫu, `sentence-rewriting.md`, `expressions.md` và bộ kiểm thử `evals/`.
- **v1.0.0**: Phiên bản nền tảng đầu tiên dựa trên 12 tầng văn phong, tách riêng tài liệu chuyên ngành ASEAN.
