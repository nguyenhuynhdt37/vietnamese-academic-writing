# Khai thác sâu tài liệu & Chống đọc lặp (Chế độ B)

Chỉ mở tệp này khi người dùng giao 1 hoặc nhiều tài liệu thật (`.docx`, `.pdf`, `.txt`, `.md`, văn kiện, báo cáo, bảng số liệu, bản thảo nhiều trang). Mục tiêu kép: **(1) đào sâu đến từng chú thích, bảng số liệu, mốc chuyển biến và mâu thuẫn giữa các nguồn**; **(2) tiết kiệm tối đa token bằng cách không bao giờ đọc lại nguyên văn tài liệu đã xử lý**.

---

## 1. Kỷ luật chống đọc lặp & tiết kiệm token (BẮT BUỘC)

Mọi lần làm việc với thư mục/tập tài liệu đều đi qua bộ nhớ đệm cục bộ `.source-cache/` (đặt trong thư mục dự án của người dùng) bằng `scripts/source_index.py`:

1. **Kiểm tra trạng thái trước, không đọc nguyên tệp thô:**
   ```bash
   python3 scripts/source_index.py sync <thư_mục_hoặc_tệp...> --cache .source-cache
   python3 scripts/source_index.py status --cache .source-cache
   ```
   - `sync` băm **SHA-256** từng tệp: tệp không đổi bị bỏ qua (`unchanged`, không phân tích lại); tệp sửa đổi tự đánh dấu phiếu ghi chú cũ là `STALE`.
   - Với `.docx`, script tự bóc tách đầy đủ **đoạn văn + bảng biểu (`T#`) + toàn bộ chú thích chân trang/cuối tài liệu (`FN#` / `EN#`)**.
   - Với `.pdf` ảnh scan (trích xuất được quá ít chữ), script đánh dấu `SCANNED_PDF`: báo thẳng cho người dùng cần bản text/OCR hoặc chụp trang cụ thể, **không tự đoán nội dung**.

2. **Luật đọc tăng dần — tuyệt đối không đọc lại cái đã đọc:**
   - **Nếu tệp đã có phiếu khai thác hợp lệ (`note: FRESH`) trong `.source-cache/notes/`:** chạy `show-notes S1 S3` (chỉ chọn đúng mã nguồn liên quan, hoặc dùng `show-notes --brief` để lướt trước) thay vì đổ toàn bộ mọi phiếu vào ngữ cảnh. **Không** gọi `read` toàn văn tệp đó nữa — chỉ gọi `search` hoặc `read --range` cho đúng 1 đoạn/chú thích khi cần kiểm tra câu trích nguyên văn hoặc câu hỏi mới chưa có trong phiếu.
   - **Nếu tệp chưa đọc hoặc mới đổi (`note: MISSING/STALE`):**
     1. Xem mục lục gọn bằng `toc <S#>` để biết các đề mục, mốc năm, số bảng và số chú thích.
     2. Dùng `search "<từ khóa / năm>"` để khoanh đúng đoạn liên quan, hoặc đọc lần lượt từng khoảng vừa phải bằng `read <S#> --range 1-25` + `--tables` + `--footnotes`.
     3. Script tự ghi nhận các khoảng đã đọc vào `.source-cache/state.json` (`read_ranges` / `unread_ranges`). **Không đọc trùng khoảng đã nằm trong `read_ranges`** trừ khi xác minh lỗi trích dẫn.
     4. Sau khi đọc sâu xong một nguồn, **lưu ngay Phiếu khai thác 5 trục thật cô đọng** bằng `save-note <S#> --file <phiếu.md>` (mục tiêu **≤ 30–35% dung lượng nguồn gốc**, khoảng 150–300 chữ/nguồn dài; với tệp ngắn dưới 3.000 ký tự chỉ lưu 5–7 gạch đầu dòng ≤ 120 chữ để phiếu luôn gọn hơn nhiều so với tệp gốc).

---

## 2. Phân tầng giá trị nguồn trước khi rút luận điểm

Trong phiếu khai thác và khi viết bài, luôn gắn nhãn tầng nguồn để không đánh đồng ý kiến bình luận với sự kiện sơ cấp:

- **`PRIMARY` (Nguồn sơ cấp / văn kiện gốc):** nghị quyết, quyết định, hiệp định, thông tư, biên bản hội nghị, báo cáo thống kê gốc, văn bia, tài liệu lưu trữ đương thời, phát biểu nguyên văn của nhân vật trong sự kiện.
- **`SECONDARY` (Nguồn thứ cấp / công trình đi trước):** bài báo tạp chí khoa học, sách chuyên khảo, luận án tham khảo, báo chí phân tích, gia phả chép muộn.
- **`DRAFT` (Bản thảo của tác giả):** chỉ dùng để hiểu mạch ý định và đối chiếu, không coi là nguồn chứng cứ độc lập.

Khi trích ý kiến từ `SECONDARY`, luôn giữ chủ thể tác giả và động từ phát ngôn (*Nguyễn Văn A cho rằng…*, *một nghiên cứu đi trước lưu ý…*). Không biến nhận định thứ cấp thành dữ kiện lịch sử hiển nhiên.

---

## 3. Phiếu khai thác sâu 5 trục (Lưu vào `.source-cache/notes/<S#>.md`)

Thay vì tóm tắt bề mặt, mỗi phiếu khai thác giữ dung lượng gọn (khoảng 250–600 chữ/nguồn) nhưng phải đào đủ **5 trục** kèm mã định vị cứng `[S#|P#]`, `[S#|T#-R#]`, `[S#|FN#]`:

1. **Thực chứng cốt lõi & trích dẫn nguyên văn đắt giá:**
   - Ngày/tháng/năm, tên văn kiện đầy đủ, số liệu kèm **đơn vị, kỳ đo, phạm vi địa bàn và mẫu số** (soi kỹ cả tiêu đề bảng và chú thích dưới bảng/chân trang!).
   - Chủ thể đi kèm **động từ thẩm quyền chính xác** (*đề xuất / tham vấn / chủ trì / thông qua / phê duyệt / ban hành / triển khai*).
   - 2–4 câu/cụm trích nguyên văn ngắn (< 40 chữ) giàu giá trị lập luận, giữ đúng chính tả gốc trong dấu `"..."` kèm vị trí `[S#|P#]` hoặc `[S#|FN#]`.
2. **Chuyển biến & đối sánh thuật ngữ giữa các mốc:**
   - Nội dung nào kế thừa từ văn kiện/giai đoạn trước, khái niệm hoặc ưu tiên nào lần đầu xuất hiện, thuật ngữ nào thay đổi hàm ý.
3. **Cơ chế triển khai (Văn bản → Thể chế → Thực tiễn):**
   - Chủ trương trên giấy được cụ thể hóa bằng công cụ nào, đã hoàn thành bao nhiêu phần, còn bao nhiêu phần đang rà soát/thử nghiệm/chưa triển khai.
4. **Đối chiếu chéo & mâu thuẫn giữa các nguồn:**
   - Ghi rõ mọi điểm lệch giữa hai tài liệu (khác con số, khác mẫu số/cách đếm, khác định nghĩa, mâu thuẫn giữa văn kiện sơ cấp với bài bình luận thứ cấp, hoặc giữa hai công trình).
5. **Khoảng trống sử liệu & ranh giới không được suy diễn:**
   - Giai đoạn bị khuyết hồ sơ, khía cạnh tư liệu không đo/không xác nhận, mối liên hệ nhân quả hay thẩm quyền nào **không đủ căn cứ kết luận**.

---

## 4. Từ phiếu khai thác sang văn bản học thuật & Hậu kiểm nguyên văn

1. **Dựng khung Luận điểm ↔ Mã chứng cứ trước khi viết:** mỗi đoạn văn phải có 1 trục luận điểm rõ, neo vào các mã nguồn cụ thể từ phiếu khai thác; tách rạch ròi 3 lớp trong văn bản: *thực chứng từ nguồn sơ cấp*, *lời dẫn/nhận định của nguồn thứ cấp*, và *phân tích tổng hợp của tác giả*.
2. **Viết theo đúng 4 nguyên tắc của `SKILL.md`:** không kể lại biên niên rời rạc, giữ độ dài câu thoáng (ưu tiên dưới ~60–70 chữ/câu, không gộp cùng lúc số liệu + trích dẫn + phản biện thành một câu dài trên 100 chữ), không bỏ rơi các giới hạn/mâu thuẫn/mẫu số đã phát hiện trong bảng biểu hay footnote.
3. **Hậu kiểm tự động trích dẫn nguyên văn (tốn 0 token LLM):**
   Lưu bản thảo ra tệp tạm rồi chạy:
   ```bash
   python3 scripts/source_index.py verify-quotes <ban_thao.txt> --cache .source-cache
   ```
   Bất kỳ câu trích trong ngoặc kép nào báo `UNMATCHED` phải được đối chiếu lại bằng `search` và sửa khớp 100% nguyên văn trước khi gửi người dùng.
4. **Trình bày gọn & xử lý mục dài (> 8 đoạn):** Khi người dùng yêu cầu viết hoặc *"hoàn thiện"* cả một mục dài (nhiều tiểu mục như `2.2.1`, `2.2.2`…), xử lý lần lượt từng tiểu mục để giữ trọn mạch ý, số liệu và toàn bộ số chú thích `[1], [2]…` (tuyệt đối không rút gọn thành bản tóm tắt). Trả trực tiếp văn bản hoàn chỉnh kèm chú thích nguồn theo đúng quy cách người dùng yêu cầu (chỉ ghi thêm cuối bài vài dòng `[Gợi ý bổ sung tư liệu: ...]` nếu phát hiện đoạn còn thiếu căn cứ; không đổ toàn bộ phiếu khai thác ra câu trả lời trừ khi người dùng hỏi xem).
