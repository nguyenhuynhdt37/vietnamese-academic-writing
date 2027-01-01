---
name: vietnamese-academic-writing
description: Soạn, biên tập, khai thác sâu tài liệu nguồn và nhận xét văn phong học thuật tiếng Việt theo giọng tác giả. Dùng cho luận văn, luận án, bài nghiên cứu khi cần biên tập đoạn, đọc sâu nhiều tài liệu (.docx/.pdf/.txt) có bộ nhớ đệm chống đọc lặp, khái quát luận điểm từ chứng cứ, đối chiếu giai đoạn hoặc viết tiểu kết.
metadata:
  version: "9.1.0"
---

# Văn phong học thuật tiếng Việt

Làm rõ điều tác giả rút ra từ tư liệu, căn cứ cho phép nhận xét và ranh giới hiệu lực của nhận xét ấy. Giữ giọng học thuật điềm tĩnh, trang trọng, súc tích và tự nhiên theo mạch công trình hiện tại. Khi chỉ yêu cầu sửa chữ hoặc nhận xét, giữ đúng giới hạn đó.

## Chọn chế độ làm việc & Xử lý lệnh ngắn tự nhiên (tiết kiệm ngữ cảnh)

Người dùng không cần nhớ tên chế độ hay tên lệnh kỹ thuật — chỉ cần nhắn tự nhiên (ví dụ: *"hoàn thiện mục 2.2"*, *"sửa đoạn này"*, *"viết mục 2.3 từ các file này"*), agent tự chọn luồng phù hợp:

- **Chưa gửi file hay văn bản:** hỏi lại đúng 1 câu ngắn xin bản nháp (và thư mục tài liệu nguồn nếu có).
- **Chế độ A · Biên tập / viết từ đoạn ngắn hoặc bản nháp đơn lẻ (không kèm tài liệu nguồn mới):** Chạy thẳng quy trình 3 lượt bên dưới (chỉ mở [câu mẫu theo chức năng](corpus/approved-sentences.md) khi cần; **không** nạp `source-mining.md` hay chạy script). Tuyệt đối không tự bịa thêm sự kiện, số liệu hay chú thích ngoài bản nháp; giữ nguyên 100% lời trích và số chú thích `[1], [2]`; chỗ nào lập luận thiếu dẫn chứng thì chỉ ghi chú gọn cuối bài dạng `[Gợi ý bổ sung tư liệu: ...]`.
- **Chế độ B · Có 1 hoặc nhiều tệp dài / tài liệu nguồn (`.docx`, `.pdf`, `.txt`, `.md`, bảng số liệu, thư mục tham khảo):** Tự động mở [quy trình khai thác sâu & chống đọc lặp](references/source-mining.md) và chạy ngầm `scripts/source_index.py` với bộ nhớ đệm `.source-cache/` trong dự án. Không đọc lại toàn văn tài liệu đã lập chỉ mục và không đổi mã băm (SHA-256); ưu tiên dùng `show-notes` chọn lọc đúng nguồn liên quan, chỉ đọc phần chưa đọc, viết theo 4 nguyên tắc bên dưới và chạy `verify-quotes` kiểm trích dẫn nguyên văn trước khi trả bài.
- **Mục dài nhiều trang (> 8 đoạn, ví dụ cả mục `2.2`):** Tự chia xử lý lần lượt từng tiểu mục (`2.2.1`, `2.2.2`…) để bảo toàn đầy đủ nội dung, số liệu, lời trích và toàn bộ số chú thích — tuyệt đối không tóm tắt rút gọn hay làm rơi chú thích.

## Bốn nguyên tắc cốt lõi

1. **Khóa thực chứng và ranh giới trước khi viết.** Giữ đủ tên chủ thể, chủ thể nguồn/báo cáo của số liệu và trích dẫn, địa danh/chi tiết nhận diện cốt lõi, định từ phạm vi (*một tỉnh*, *một tòa án*, *một nghiên cứu*, *khảo sát*), mẫu số/nhóm con, nguyên văn trích dẫn + chú thích, sắc thái chắc chắn (*không xác nhận* ≠ *chưa xác nhận*, *tương tự*, *có thể* ≠ *đã*, *sau phiên biểu quyết* ≠ *điều kiện bắt buộc*, *phân định* ≠ *kết hợp* khi chỉ có một trường hợp) và ranh giới thẩm quyền (*đề xuất / tham khảo / soạn dự thảo* ≠ *ban hành / công nhận / quyết định*). Không tự thêm quan hệ ngoài nguồn (*Trong khuôn khổ…*, *để…* chỉ mục đích, *nhất là khi…* giải thích trực tiếp, *trước khi… quyết định*, hay đối sánh *không làm thay đổi…* khi nguồn không đối chiếu); không mang mốc/khẳng định suy diễn từ đoạn thô (*năm tới*, *phần lớn*), không mở rộng phạm vi (*hội đồng trường* → *các cơ sở đào tạo*; *ASEAN* → *khu vực* rộng hơn khi ngữ cảnh chỉ bàn kinh tế ASEAN), và chỉ dùng *kế thừa* khi tư liệu xác nhận việc tiếp nhận nội dung cũ. Khi số liệu hai kỳ khác đơn vị đo và phạm vi, nêu rõ không xác định được chiều tăng hay giảm thực tế (không chỉ bác mức chênh lệch bề mặt).
2. **Đưa nhận định khái quát lên trước dẫn chứng, chọn đúng điểm ngắt nhịp.** Không kể dài 70–100 chữ rồi gắn đuôi rào đón lặp khuôn ở cuối câu. Mở trực diện vào luận điểm hoặc ranh giới hiệu lực (bảo đảm vế mở đầu không vượt chứng cứ), rồi tách dẫn chứng gọn bằng dấu hai chấm (`:`) hoặc vế *vì / bởi* khi có 1–2 cụm chứng cứ. Nếu một câu phải đối chiếu hai giai đoạn nhiều chi tiết, **không dồn 4–5 mệnh đề sau dấu `:`** — tách nhịp cân bằng bằng dấu chấm phẩy (`; tuy nhiên,`, `; song`) để hơi đọc thoáng. Khi viết tiểu kết/đoạn kết, giữ **trọng tâm nhận định ở cuối câu 2** (đưa phương thức/hoạt động lên đầu câu, không kết đoạn bằng liệt kê hoạt động), và khoanh phạm vi tự nhiên (*tại nhà xuất bản này*, không lộ khẩu khí đáp đề kiểu *trường hợp riêng lẻ này không cho phép suy rộng…*).
3. **Cú pháp thoáng, tối đa một trạng ngữ mở câu và đa dạng hóa chủ ngữ.** Không chồng hai ba trạng ngữ đầu câu, không nén quá hai tầng định ngữ lồng trong mệnh đề *do…* hay *khi…*, và không lặp chấm phẩy cơ học (*; tiếp đó…; theo đó…*). Mỗi câu có chủ ngữ ngữ pháp rõ nhưng thay đổi linh hoạt theo đối tượng bài (*kết quả khảo sát*, *hai báo cáo này*, *hồ sơ lưu trữ*, *những dữ kiện này*) — tuyệt đối không đóng dấu lặp khuôn *tư liệu hiện có chưa đủ căn cứ…*, không mở hai câu liền nhau bằng cùng giới từ (*Trong… / Trong…*), và dùng từ thay thế đúng phạm vi (*Hiệp hội*, *liên kết này*) để tránh lặp dày một tên riêng ba lần trong hai câu.
4. **Giữ giọng học thuật tiết chế, tuyệt đối không "dán" từ kho mẫu sang ngành khác.** Kho mẫu ASEAN chỉ dùng để học **nhịp chuyển từ chứng cứ sang nhận định, cách đổi điểm nhìn sang chủ thể và cách đặt trọng tâm ở cuối câu**. Không bê từ chuyên ngành chính sách (*cụ thể hóa*, *thực thi*, *có hiệu lực*, *quyết sách*, *khuôn khổ*) sang y tế, khảo cổ, văn học, âm nhạc hay giáo dục khi tư liệu không dùng. Tránh khuôn công vụ (*Đối với việc…*, *Đối với kết quả…*, *công tác…*, *phần việc…*), lối bị động văn dịch (*không thể được diễn giải trực tiếp như…*), từ khẩu ngữ/hùng biện (*trùng dịp*, *Xuyên suốt…*, *nói rằng*, *đúng như… từng nhấn mạnh*, *vốn…*), từ nặng sắc thái quy chụp (*quy kết* khi cần trung tính) và sáo ngữ AI.

## Quy trình biên tập ba lượt

1. **Lượt 1 · Khóa thực chứng & chia trục.** Xác định chức năng đoạn và mạch nối ngữ cảnh: nếu có đoạn trước, lấy đúng chủ thể, phạm vi (*ASEAN / Hiệp hội*, *kinh tế*), mốc và động từ (*thúc đẩy thực hiện*) từ đoạn trước rồi khái quát phần đã kể thay vì lặp nguyên tên văn bản dài; nếu là đoạn rời, giữ phạm vi khái quát. Khóa toàn bộ định từ (*một…*, *khảo sát*), chi tiết nhận diện, chủ thể nguồn, mẫu số, thẩm quyền và ranh giới không được vượt.
2. **Lượt 2 · Dựng văn theo trục nhận định.** Chọn cấu trúc phù hợp độ dài: với 1–2 cụm chứng cứ dùng `nhận định: dẫn chứng` hoặc `nhận định, vì/bởi...`; với hai giai đoạn nhiều chi tiết dùng `; tuy nhiên,`; với 3–5 câu tách rõ câu luận điểm, câu dẫn chứng và câu giới hạn; với đoạn kết đặt phương thức lên trước và chốt ý nghĩa ở cuối câu 2. Tra 1–2 câu cùng chức năng tại [câu mẫu theo chức năng](corpus/approved-sentences.md) để căn nhịp — không nạp đồng loạt toàn bộ tệp phụ trợ.
3. **Lượt 3 · Tự kiểm kép (Khoa học × Văn phong).**
   - *Soát khoa học:* rà từng chữ với tư liệu gốc để chặn rơi định từ (*một…*, *khảo sát*), rơi chi tiết nguồn/địa danh/bối cảnh (*sau đợt sơn lại…*), trộn ý kiến cá nhân thành nhận định tác giả, gán quan hệ nối ngoài nguồn, đánh tráo thẩm quyền/thể bị động, bỏ sót một vế loại trừ nhân quả, hoặc thêm *kế thừa* khi thiếu căn cứ.
   - *Soát văn phong:* đọc thành tiếng kiểm độ thoáng câu 1 (không chồng trạng ngữ, không dồn 4–5 vế sau dấu `:`), kiểm trọng tâm cuối đoạn kết (không kết bằng liệt kê hoạt động hay giọng đáp đề), xóa lặp tên riêng/lặp khuôn rào đón, bỏ khuôn hành chính và từ lệch ngành. Trả trực tiếp bản hoàn chỉnh đúng định dạng yêu cầu; không kèm phương án, bảng chấm hay giải thích trừ khi người dùng yêu cầu.

## Tài liệu tra cứu theo nhu cầu

Chỉ mở khi tác vụ thực sự cần:

- Đọc sâu nhiều tài liệu (`.docx`/`.pdf`/`.txt`), quản lý bộ nhớ đệm `.source-cache/` và kiểm trích dẫn nguyên văn: [khai thác sâu tài liệu](references/source-mining.md), `scripts/source_index.py`.
- Tính kế thừa, vai trò trong công việc chung hoặc đổi điểm nhìn đoạn kết: [lựa chọn biên tập E01](editorial/preferences.md).
- Nâng tầng khái quát hoặc chọn tổ chức đoạn theo chức năng: [Phát triển luận điểm](references/argument.md), [Giọng tác giả theo chức năng](references/voice.md).
- Mục dài, chỉnh nhiều đoạn liên tiếp hoặc phân tích 12 tầng: [36 đoạn chuẩn](corpus/approved-paragraphs.md), [12 tầng](references/12-tang.md), [ngữ cảnh](references/context.md).
- Tháo danh từ hóa, mệnh đề nhượng bộ, chọn cụm từ hoặc đổi ngành: [dựng lại câu](references/sentence-rewriting.md), [cụm từ](references/expressions.md), [các cặp minh họa](examples/before-after.md), [ví dụ ngoài lĩnh vực mẫu](examples/cross-domain.md).
- Đối chiếu hai phương án cho đoạn khó, cập nhật mẫu duyệt mới hoặc chấm thử: [Đối chiếu hai phương án](references/review.md), [ghi nhận quyết định biên tập](editorial/update.md), [hai thang đánh giá](evals/evaluation-rubric.md).
