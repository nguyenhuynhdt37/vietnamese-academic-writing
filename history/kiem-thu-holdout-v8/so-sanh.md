# Báo cáo kiểm thử Holdout 100% mới (`H01–H12`) — Không dùng skill · v4.0.1 · v7.0.0 · v8.2.0

Kiểm chứng khả năng tổng quát hóa thực tế (chống học tủ / overfit) với **`v8.2.0` khóa cứng không chỉnh sửa**, chạy trên **12 đề hoàn toàn mới** phủ đủ 8 dạng viết học thuật (khử giọng AI, dẫn nhập mục, phân tích văn kiện có trích dẫn, đối chiếu hai giai đoạn, số liệu chuỗi thời gian hai chiều, câu dài có mệnh đề nhượng bộ ngoài ASEAN, tiểu kết 3 đoạn ASEAN, tổng quan ý kiến trái chiều, sửa nhẹ cục bộ không thêm ý, phân tầng thẩm quyền pháp lý, phê phán sử liệu và phân tích thực nghiệm kỹ thuật). Bốn giám khảo độc lập (2 Văn phong + 2 Khoa học) chấm ẩn danh cân bằng vị trí Latin-square (mỗi phiên bản xuất hiện đúng 3 lần ở mỗi nhãn `W, X, Y, Z`), tổng **192 lượt chấm**.

## 1. Thang 1 · Độ giống văn phong chuẩn (0–10)

| Bài | Không skill | v4.0.1 | v7.0.0 | **v8.2.0** |
|---|---:|---:|---:|---:|
| H01 · Khử giọng AI sáo rỗng (Kinh tế số) | 8.00 | 7.00 | 7.00 | **10.00** |
| H02 · Dẫn nhập tiểu mục (VN–EU xanh) | 6.50 | 7.00 | 9.50 | **9.00** |
| H03 · Phân tích văn kiện [5] (Giáo dục) | 9.00 | 7.00 | 6.50 | **9.50** |
| H04 · Đối chiếu 2 giai đoạn (Đô thị) | 8.50 | 7.00 | 7.00 | **8.00** |
| H05 · Số liệu 2 chiều (Xuất khẩu cá tra) | 7.00 | 6.00 | 8.00 | **8.50** |
| H06 · Câu dài + nhượng bộ (Y tế) | 9.00 | 5.50 | 4.50 | **6.50** |
| H07 · Tiểu kết 3 đoạn (Khí tượng ASEAN) | 4.50 | 7.00 | 8.00 | **6.50** |
| H08 · Tổng quan trái chiều (XHH GD) | 6.00 | 9.00 | 7.00 | **9.00** |
| H09 · Sửa nhẹ cục bộ (Báo chí 1936–39) | 10.00 | 10.00 | 10.00 | **10.00** |
| H10 · Phân tầng thẩm quyền (Luật HC) | 8.00 | 6.50 | 9.50 | **7.50** |
| H11 · Phê phán sử liệu (Bia 1742/1928) | 5.50 | 7.50 | 8.00 | **9.50** |
| H12 · Kết quả thực nghiệm (Hấp phụ Cu2+) | 7.00 | 6.00 | 7.50 | **9.50** |
| **Trung bình 12 đề** | **7.417** | **7.125** | **7.708** | **8.625** |
| Giám khảo 1 | 7.833 | 7.333 | 8.083 | **8.750** |
| Giám khảo 2 | 7.000 | 6.917 | 7.333 | **8.500** |

- Độ nhất trí 2 giám khảo: trùng tuyệt đối **21/48**, lệch trung bình **0.729**, lệch tối đa **2**.
- Đối đầu `v8.2.0` vs `Không skill`: **8 thắng – 1 hòa – 3 thua**.
- Đối đầu `v8.2.0` vs `v4.0.1`: **9 thắng – 2 hòa – 1 thua**.
- Đối đầu `v8.2.0` vs `v7.0.0`: **8 thắng – 1 hòa – 3 thua**.

## 2. Thang 2 · Chất lượng khoa học (0–10)

| Bài | Không skill | v4.0.1 | v7.0.0 | **v8.2.0** |
|---|---:|---:|---:|---:|
| H01 · Khử giọng AI sáo rỗng (Kinh tế số) | 10.00 | 10.00 | 9.00 | **10.00** |
| H02 · Dẫn nhập tiểu mục (VN–EU xanh) | 9.00 | 8.50 | 9.00 | **10.00** |
| H03 · Phân tích văn kiện [5] (Giáo dục) | 9.00 | 10.00 | 10.00 | **9.00** |
| H04 · Đối chiếu 2 giai đoạn (Đô thị) | 10.00 | 10.00 | 9.00 | **10.00** |
| H05 · Số liệu 2 chiều (Xuất khẩu cá tra) | 10.00 | 10.00 | 9.00 | **10.00** |
| H06 · Câu dài + nhượng bộ (Y tế) | 9.00 | 9.50 | 8.50 | **10.00** |
| H07 · Tiểu kết 3 đoạn (Khí tượng ASEAN) | 8.00 | 9.00 | 9.50 | **9.50** |
| H08 · Tổng quan trái chiều (XHH GD) | 10.00 | 10.00 | 9.00 | **10.00** |
| H09 · Sửa nhẹ cục bộ (Báo chí 1936–39) | 10.00 | 10.00 | 10.00 | **10.00** |
| H10 · Phân tầng thẩm quyền (Luật HC) | 9.00 | 9.00 | 10.00 | **10.00** |
| H11 · Phê phán sử liệu (Bia 1742/1928) | 9.00 | 10.00 | 10.00 | **10.00** |
| H12 · Kết quả thực nghiệm (Hấp phụ Cu2+) | 10.00 | 10.00 | 9.50 | **10.00** |
| **Trung bình 12 đề** | **9.417** | **9.667** | **9.375** | **9.875** |
| Giám khảo 1 | 9.333 | 9.667 | 9.333 | **9.917** |
| Giám khảo 2 | 9.500 | 9.667 | 9.417 | **9.833** |

- Độ nhất trí 2 giám khảo: trùng tuyệt đối **41/48**, lệch trung bình **0.167**, lệch tối đa **2**.
- Đối đầu `v8.2.0` vs `Không skill`: **5 thắng – 7 hòa – 0 thua**.
- Đối đầu `v8.2.0` vs `v4.0.1`: **4 thắng – 7 hòa – 1 thua**.
- Đối đầu `v8.2.0` vs `v7.0.0`: **7 thắng – 4 hòa – 1 thua**.

## 3. Hai điểm yếu thật còn quan sát thấy trên tập Holdout

- **H06 (Y tế — Văn phong 6,50 / Khoa học 10,00):** `v8.2.0` giữ lại vế đuôi mơ hồ từ đoạn thô (*có thể mang lại tác dụng lâu dài trong các giai đoạn sau*) để bảo toàn nội dung gốc, khiến nhịp văn kém gọn hơn bản không dùng skill (cắt sạch đuôi sáo nên đạt 9,00 Văn phong nhưng mất 1 điểm Khoa học vì nới *nhóm bác sĩ* thành *đội ngũ bác sĩ*).
- **H07 (Tiểu kết 3 đoạn ASEAN — Văn phong 6,50 / Khoa học 9,50):** `v8.2.0` giữ chuẩn cả hai giới hạn (thử nghiệm 6/10 nước, khung 2026–2030 đang soạn thảo), nhưng câu 2 mở đầu bằng cụm liệt kê dài 3 hoạt động sau *Thông qua việc…* khiến nhịp kém gọn hơn `v7` (8,00 Văn phong).

## 4. Toàn văn 48 bài làm và nhận xét giám khảo ẩn danh

### H01 · Khử giọng AI sáo rỗng (Kinh tế số)

**Không skill**

> Khảo sát năm 2024 trên 210 doanh nghiệp vừa và nhỏ tại ba tỉnh đồng bằng sông Hồng ghi nhận 64% đơn vị đã sử dụng thanh toán không tiền mặt, trong khi 28% sử dụng phần mềm quản trị đơn hàng. Kết quả này cho thấy các doanh nghiệp được khảo sát áp dụng công cụ số phổ biến hơn ở khâu thanh toán so với khâu quản trị đơn hàng. Tuy nhiên, do khảo sát chưa thu thập dữ liệu về tỷ suất lợi nhuận hay chi phí vận hành, tư liệu hiện có chưa đủ cơ sở để đánh giá tác động của các công cụ này đến hiệu quả kinh doanh.

**v4.0.1**

> Khảo sát năm 2024 trên 210 doanh nghiệp vừa và nhỏ tại ba tỉnh đồng bằng sông Hồng ghi nhận 64% đơn vị đã sử dụng thanh toán không tiền mặt, trong khi tỷ lệ đơn vị sử dụng phần mềm quản trị đơn hàng ở mức 28%. Kết quả này cho thấy mức độ ứng dụng công cụ chuyển đổi số trong nhóm doanh nghiệp trên không đồng đều giữa khâu thanh toán và khâu quản trị đơn hàng. Tuy nhiên, do khảo sát chưa thu thập dữ liệu về tỷ suất lợi nhuận hay chi phí vận hành, hiện chưa đủ căn cứ để đánh giá tác động của việc áp dụng các công cụ này đối với hiệu quả kinh doanh.

**v7.0.0**

> Khảo sát năm 2024 trên 210 doanh nghiệp vừa và nhỏ tại ba tỉnh đồng bằng sông Hồng ghi nhận 64% đơn vị đã sử dụng thanh toán không tiền mặt và 28% sử dụng phần mềm quản trị đơn hàng. Kết quả trên cho thấy các doanh nghiệp trong mẫu khảo sát ứng dụng công cụ số phổ biến hơn ở khâu thanh toán, trong khi mức độ áp dụng cho quản trị đơn hàng còn thấp. Do khảo sát chưa thu thập dữ liệu về tỷ suất lợi nhuận hay chi phí vận hành, hiện chưa đủ căn cứ để đánh giá tác động của các công cụ này đối với hiệu quả kinh doanh.

**v8.2.0**

> Khảo sát năm 2024 trên 210 doanh nghiệp vừa và nhỏ tại ba tỉnh đồng bằng sông Hồng cho thấy mức độ áp dụng các giải pháp số khác biệt rõ giữa khâu thanh toán và quản trị đơn hàng. Cụ thể, 64% đơn vị đã sử dụng thanh toán không tiền mặt, trong khi tỷ lệ sử dụng phần mềm quản trị đơn hàng là 28%. Vì khảo sát chưa thu thập dữ liệu về tỷ suất lợi nhuận hay chi phí vận hành, những con số này mới phản ánh tình hình sử dụng của nhóm doanh nghiệp trên, chưa cho phép đánh giá hiệu quả kinh doanh.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=v4, X=no_skill, Y=v7, Z=v8_2] (no_skill=8 (332) · v4=7 (322) · v7=7 (322) · v8_2=10 (433)): W còn rườm và danh từ hóa nhẹ ("tỷ lệ đơn vị sử dụng ... ở mức 28%", "công cụ chuyển đổi số", "việc áp dụng các công cụ này đối với") kèm câu kết khuyết chủ ngữ ("hiện chưa đủ căn cứ"); X gọn câu và rõ chủ ngữ câu kết ("tư liệu hiện có chưa đủ cơ sở") nhưng lặp "khảo sát" cả ba câu, lặp "khâu" và câu 2 diễn xuôi lại câu 1; Y chêm sắc thái chủ quan nhẹ ("còn thấp"), lặp "khảo sát", chuyển sang câu kết đột ngột vì thiếu từ nối tương phản và khuyết chủ ngữ; Z bố cục diễn dịch sắc nét, bỏ sạch danh từ hóa nặng, câu kết phân ranh rõ phạm vi dữ liệu ("mới phản ánh tình hình sử dụng..., chưa cho phép đánh giá hiệu quả kinh doanh") với nhịp câu tự nhiên nhất.
- **Văn phong 2** [W=no_skill, X=v8_2, Y=v7, Z=v4] (no_skill=8 (323) · v4=7 (223) · v7=7 (322) · v8_2=10 (433)): X tự nhiên nhất, khái quát trước rồi dẫn số liệu và phân ranh rõ "mới phản ánh tình hình sử dụng..., chưa cho phép đánh giá"; W tiết chế, có chủ ngữ câu 3 nhưng lặp "khảo sát" ba lần và kết hơi khuôn; Y nhận định "còn thấp" hơi định tính, sượng cụm "áp dụng cho quản trị đơn hàng", câu 3 khuyết chủ ngữ; Z còn cụm "công cụ chuyển đổi số", danh từ hóa "tác động của việc áp dụng" và rườm "ở mức 28%".
- **Khoa học 1** [W=v7, X=v4, Y=no_skill, Z=v8_2] (no_skill=10 (433) · v4=10 (433) · v7=9 (423) · v8_2=10 (433)): Cả bốn đúng dữ kiện, mẫu 210 DNVVN ở ba tỉnh đồng bằng sông Hồng và giữ giới hạn chưa có lợi nhuận hay chi phí vận hành; X, Y, Z đối sánh thuần mô tả (Z tách rõ tình hình sử dụng với hiệu quả kinh doanh), riêng W đánh giá 28% là "còn thấp" khi tư liệu không nêu ngưỡng chuẩn.
- **Khoa học 2** [W=v7, X=no_skill, Y=v8_2, Z=v4] (no_skill=10 (433) · v4=10 (433) · v7=9 (423) · v8_2=10 (433)): Cả bốn đúng số liệu và giới hạn; X, Y, Z đối chiếu trung tính (Y chốt chặt "mới phản ánh tình hình sử dụng", X giữ "tư liệu hiện có", Z dùng "không đồng đều"), riêng W thêm nhận định chuẩn hóa ngoài nguồn "còn thấp" cho mức 28%.

### H02 · Dẫn nhập tiểu mục (VN–EU xanh)

**Không skill**

> Trong bối cảnh Hiệp định Thương mại tự do Việt Nam – EU (EVFTA) có hiệu lực từ tháng 8/2020 và Cơ chế điều chỉnh biên giới carbon (CBAM) của Liên minh châu Âu bắt đầu giai đoạn chuyển tiếp từ tháng 10/2023, các tiêu chuẩn xanh châu Âu đặt ra những yêu cầu điều chỉnh đáng chú ý đối với định hướng sản xuất xuất khẩu của Việt Nam. Tiểu mục dưới đây phân tích tác động này trên hai phương diện: điều chỉnh khung chính sách trong nước và thay đổi quy trình sản xuất của doanh nghiệp xuất khẩu.

**v4.0.1**

> Việc Hiệp định Thương mại tự do Việt Nam – EU (EVFTA) có hiệu lực từ tháng 8/2020 và Cơ chế điều chỉnh biên giới carbon (CBAM) của Liên minh châu Âu bắt đầu giai đoạn chuyển tiếp từ tháng 10/2023 đã đặt ra những yêu cầu mới đối với hoạt động xuất khẩu sang thị trường châu Âu. Trong bối cảnh đó, các tiêu chuẩn xanh châu Âu trở thành một nhân tố có tác động đáng chú ý đến định hướng sản xuất xuất khẩu của Việt Nam. Tác động này sẽ được phân tích trên hai phương diện: điều chỉnh khung chính sách trong nước và thay đổi quy trình sản xuất của doanh nghiệp xuất khẩu.

**v7.0.0**

> Hiệp định Thương mại tự do Việt Nam – EU (EVFTA) có hiệu lực từ tháng 8/2020; đến tháng 10/2023, Cơ chế điều chỉnh biên giới carbon (CBAM) của Liên minh châu Âu bắt đầu giai đoạn chuyển tiếp. Gắn với hai khuôn khổ này, các tiêu chuẩn xanh châu Âu đặt ra những yêu cầu mới đối với định hướng sản xuất xuất khẩu của Việt Nam. Tiểu mục này phân tích tác động của các tiêu chuẩn đó trên hai phương diện: điều chỉnh khung chính sách trong nước và thay đổi quy trình sản xuất của doanh nghiệp xuất khẩu.

**v8.2.0**

> Hiệp định Thương mại tự do Việt Nam – EU (EVFTA) có hiệu lực từ tháng 8/2020; từ tháng 10/2023, Cơ chế điều chỉnh biên giới carbon (CBAM) của Liên minh châu Âu bắt đầu giai đoạn chuyển tiếp. Trong bối cảnh đó, các tiêu chuẩn xanh châu Âu trở thành nhân tố tác động đến định hướng sản xuất xuất khẩu của Việt Nam. Tiểu mục phân tích tác động này trên hai phương diện: điều chỉnh khung chính sách trong nước và thay đổi quy trình sản xuất của doanh nghiệp xuất khẩu.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=v4, X=v7, Y=no_skill, Z=v8_2] (no_skill=7 (322) · v4=7 (322) · v7=10 (433) · v8_2=9 (333)): W mở câu 1 bằng cụm danh từ hóa rất nặng ("Việc Hiệp định... và Cơ chế... đã đặt ra"), câu 2 hơi đệm chữ ("một nhân tố có tác động đáng chú ý") và câu kết bị động ("sẽ được phân tích"); X cân nhịp, gọn chữ, gọi tên trúng tầng nghĩa ("Gắn với hai khuôn khổ này") và nối mượt sang câu chỉ dẫn ("Tiểu mục này phân tích tác động của các tiêu chuẩn đó"); Y nhồi hai mốc bối cảnh vào trạng ngữ mở đầu dài ("Trong bối cảnh..."), câu 2 dùng "tác động này" thiếu tiền ngữ trực tiếp ở câu 1 và lặp từ "điều chỉnh"; Z mạch lạc, ngắn gọn và đúng chức năng dẫn nhập, chỉ hơi phẳng ở "trở thành nhân tố tác động" và hơi cụt ở "Tiểu mục phân tích".
- **Văn phong 2** [W=v4, X=no_skill, Y=v8_2, Z=v7] (no_skill=6 (222) · v4=7 (322) · v7=9 (333) · v8_2=9 (432)): Y tiết chế, chuẩn ngữ nghĩa và nhịp câu gọn nhưng câu 2 lặp sát tên mục và "Tiểu mục phân tích" hơi cộc; Z chuyển ý sắc bằng "Gắn với hai khuôn khổ này", câu 3 mượt nhưng hơi lệch kết hợp "yêu cầu mới đối với định hướng"; W nặng chủ ngữ danh từ hóa "Việc..." kéo dài ở câu 1, đệm "một nhân tố có tác động đáng chú ý" và bị động "sẽ được phân tích"; X dồn câu 1 quá dài và câu 2 gọi "tác động này" dù câu 1 chưa nêu "tác động".
- **Khoa học 1** [W=no_skill, X=v7, Y=v4, Z=v8_2] (no_skill=9 (423) · v4=8 (323) · v7=9 (423) · v8_2=10 (433)): Z chặt chẽ nhất khi chỉ đặt EVFTA và CBAM làm bối cảnh và giữ trung tính "nhân tố tác động"; W đẩy nhẹ "yêu cầu điều chỉnh đáng chú ý", X đẩy nhẹ "Gắn với hai khuôn khổ này" và "yêu cầu mới"; Y đẩy xa nhất khi gán tác động đã xảy ra cho EVFTA và CBAM đối với "thị trường châu Âu" (mờ phạm vi EU) kèm "tác động đáng chú ý".
- **Khoa học 2** [W=no_skill, X=v4, Y=v8_2, Z=v7] (no_skill=9 (423) · v4=9 (423) · v7=9 (423) · v8_2=10 (433)): Cả bốn đúng mốc EVFTA/CBAM và hai phương diện; Y trung tính và bám sát tư liệu nhất, trong khi W thêm "yêu cầu điều chỉnh đáng chú ý", Z thêm "Gắn với hai khuôn khổ này" và "yêu cầu mới", còn X đẩy khẳng định rõ nhất với "đã đặt ra những yêu cầu mới... đáng chú ý".

### H03 · Phân tích văn kiện [5] (Giáo dục)

**Không skill**

> Quyết định số 14/QĐ-BGDDT ban hành năm 2016 xác định chủ trương "chuyển trọng tâm đánh giá từ kiểm tra ghi nhớ sang đánh giá năng lực vận dụng"[5]. Cụ thể hóa chủ trương này ở khâu thiết kế công cụ đánh giá, năm 2018, Bộ Giáo dục và Đào tạo ban hành hướng dẫn xây dựng ma trận đề kiểm tra theo bốn mức độ nhận thức cho 6 môn học ở bậc trung học phổ thông. Tuy nhiên, do tư liệu hiện có chưa gồm báo cáo tổng kết mức độ áp dụng hướng dẫn này tại từng địa phương, các văn kiện trên mới phản ánh định hướng chính sách ở cấp ban hành, chưa đủ cơ sở để đánh giá mức độ thực thi trên thực tế.

**v4.0.1**

> Quyết định số 14/QĐ-BGDDT ban hành năm 2016 xác định chủ trương "chuyển trọng tâm đánh giá từ kiểm tra ghi nhớ sang đánh giá năng lực vận dụng"[5]. Đến năm 2018, Bộ Giáo dục và Đào tạo ban hành hướng dẫn xây dựng ma trận đề kiểm tra theo bốn mức độ nhận thức cho 6 môn học ở bậc trung học phổ thông. Hai văn bản này cho thấy chủ trương đổi mới đánh giá đã được cụ thể hóa bước đầu về mặt chuyên môn, song do tư liệu hiện có chưa bao gồm báo cáo tổng kết mức độ áp dụng hướng dẫn năm 2018 tại từng địa phương, hiện chưa đủ căn cứ để đánh giá thực tiễn triển khai.

**v7.0.0**

> Quyết định số 14/QĐ-BGDDT ban hành năm 2016 xác định chủ trương "chuyển trọng tâm đánh giá từ kiểm tra ghi nhớ sang đánh giá năng lực vận dụng"[5]. Đến năm 2018, Bộ Giáo dục và Đào tạo ban hành hướng dẫn xây dựng ma trận đề kiểm tra theo bốn mức độ nhận thức cho 6 môn học ở bậc trung học phổ thông. Hai văn bản này cho thấy định hướng đổi mới đánh giá đã bước đầu được cụ thể hóa thành công cụ chuyên môn đối với 6 môn học nêu trên, song do tư liệu hiện có chưa gồm báo cáo tổng kết mức độ áp dụng hướng dẫn này tại từng địa phương, chưa đủ căn cứ để đánh giá tình hình triển khai trên thực tế.

**v8.2.0**

> Hai văn kiện năm 2016 và 2018 cho thấy định hướng đổi mới kiểm tra, đánh giá không chỉ dừng ở chủ trương chung mà đã có thêm hướng dẫn chuyên môn cụ thể. Quyết định số 14/QĐ-BGDDT ban hành năm 2016 xác định chủ trương "chuyển trọng tâm đánh giá từ kiểm tra ghi nhớ sang đánh giá năng lực vận dụng"[5]; đến năm 2018, Bộ Giáo dục và Đào tạo ban hành hướng dẫn xây dựng ma trận đề kiểm tra theo bốn mức độ nhận thức cho 6 môn học ở bậc trung học phổ thông. Tuy nhiên, hai văn kiện trên mới phản ánh định hướng ở cấp ban hành, bởi nguồn tư liệu chưa có báo cáo tổng kết mức độ áp dụng hướng dẫn này tại từng địa phương.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=v7, X=no_skill, Y=v8_2, Z=v4] (no_skill=10 (433) · v4=7 (322) · v7=7 (322) · v8_2=9 (333)): W có hai câu đầu gọn nhưng câu 3 dồn nặng vế ("song do..., chưa đủ căn cứ..."), khuyết chủ ngữ vế cuối, lặp "6 môn học" và hơi rườm ("tình hình triển khai trên thực tế"); X nâng tầm phân tích ngay từ câu 2 ("Cụ thể hóa chủ trương này ở khâu thiết kế công cụ đánh giá"), câu kết rõ chủ ngữ và đối lập sắc giữa "định hướng chính sách ở cấp ban hành" với "mức độ thực thi trên thực tế"; Y mở câu chủ đề sắc ("không chỉ dừng ở chủ trương chung...") và câu kết gọn rõ, chỉ hơi mộc ở "đã có thêm hướng dẫn chuyên môn cụ thể" và lặp "hai văn kiện"; Z cũng dồn nặng câu kết với "song do..., hiện chưa đủ căn cứ...", lặp sát nhau "hiện có" và "hiện chưa", cụm "về mặt chuyên môn" hơi chung.
- **Văn phong 2** [W=v7, X=v4, Y=no_skill, Z=v8_2] (no_skill=8 (323) · v4=7 (322) · v7=6 (312) · v8_2=10 (433)): Z khái quát sắc từ câu đầu, ghép chứng cứ bằng dấu chấm phẩy gọn, kết tự nhiên "ở cấp ban hành, bởi nguồn tư liệu chưa có"; Y cài ý "Cụ thể hóa chủ trương này ở khâu thiết kế công cụ đánh giá" tốt nhưng lặp "mức độ", hơi dư "thực thi trên thực tế" và giữ "chưa gồm"; X sửa "chưa bao gồm" mượt hơn W nhưng câu 3 vẫn dồn dài và khuyết chủ ngữ "hiện chưa đủ căn cứ"; W dồn câu 3 nặng vế, nối hụt ", song do..., chưa đủ căn cứ" và lặp "6 môn học nêu trên".
- **Khoa học 1** [W=no_skill, X=v8_2, Y=v7, Z=v4] (no_skill=9 (423) · v4=10 (433) · v7=10 (433) · v8_2=9 (423)): Cả bốn giữ nguyên trích dẫn và chú thích [5] cùng đủ dữ kiện; Y (giữ rõ phạm vi "6 môn học nêu trên") và Z tách rạch ròi khâu ban hành với giới hạn chưa đủ căn cứ đánh giá thực tiễn; W tự gán mục đích "Cụ thể hóa chủ trương này" ở câu 2, còn X đảo nhẹ quan hệ chứng cứ ở câu 3 ("mới phản ánh định hướng ở cấp ban hành, bởi nguồn tư liệu chưa có báo cáo tổng kết").
- **Khoa học 2** [W=v7, X=no_skill, Y=v4, Z=v8_2] (no_skill=9 (423) · v4=10 (433) · v7=10 (433) · v8_2=9 (423)): Cả bốn giữ đúng trích dẫn và chú thích [5]; W và Y chặt về logic giới hạn (W giữ thêm phạm vi "6 môn học nêu trên" ở câu kết), X hơi gán mục đích trực tiếp bằng cụm "Cụ thể hóa chủ trương này", còn Z ngược quan hệ nhân quả ở câu 3 ("mới phản ánh định hướng ở cấp ban hành, bởi nguồn tư liệu chưa có báo cáo tổng kết").

### H04 · Đối chiếu 2 giai đoạn (Đô thị)

**Không skill**

> Trong giai đoạn 1998–2008, quy hoạch giao thông của thành phố X tập trung mở rộng các tuyến đường vành đai và nâng cấp các trục quốc lộ nối cảng biển. Bước sang giai đoạn 2009–2022, trọng tâm quy hoạch được mở rộng theo hướng bổ sung các dự án vận tải công cộng khối lượng lớn và tổ chức lại điểm trung chuyển liên phương thức, song vẫn giữ tính tiếp nối khi hoạt động nâng cấp đường vành đai tiếp tục được triển khai.

**v4.0.1**

> Từ năm 1998 đến năm 2022, quy hoạch giao thông của thành phố X chuyển dịch theo hướng mở rộng trọng tâm sang giao thông công cộng và kết nối liên phương thức, song vẫn duy trì tính tiếp nối thay vì chấm dứt hoàn toàn hoạt động nâng cấp hạ tầng của giai đoạn trước. Cụ thể, nếu giai đoạn 1998–2008 tập trung mở rộng các tuyến đường vành đai và nâng cấp các trục quốc lộ nối cảng biển, thì sang giai đoạn 2009–2022, quy hoạch bổ sung các dự án vận tải công cộng khối lượng lớn và tổ chức lại điểm trung chuyển liên phương thức, trong khi việc nâng cấp đường vành đai vẫn tiếp tục được triển khai.

**v7.0.0**

> Nếu trong giai đoạn 1998–2008, quy hoạch giao thông của thành phố X tập trung mở rộng các tuyến đường vành đai và nâng cấp các trục quốc lộ nối cảng biển, thì sang giai đoạn 2009–2022, quy hoạch bổ sung các dự án vận tải công cộng khối lượng lớn và tổ chức lại điểm trung chuyển liên phương thức, đồng thời tiếp tục triển khai nâng cấp đường vành đai. Sự chuyển dịch này cho thấy trọng tâm quy hoạch của thành phố đã mở rộng theo hướng tích hợp thêm hệ thống giao thông công cộng và tổ chức kết nối giữa các phương thức, mang tính tiếp nối thay vì chấm dứt định hướng nâng cấp hạ tầng đường bộ trước đó.

**v8.2.0**

> Từ năm 1998 đến năm 2022, quy hoạch giao thông của thành phố X chuyển dịch trọng tâm theo hướng mở rộng phạm vi, bổ sung các cấu phần vận tải mới đồng thời tiếp nối một phần hạ tầng đã triển khai từ giai đoạn trước. Nếu giai đoạn 1998–2008 tập trung mở rộng các tuyến đường vành đai và nâng cấp các trục quốc lộ nối cảng biển, thì sang giai đoạn 2009–2022, quy hoạch bổ sung các dự án vận tải công cộng khối lượng lớn và tổ chức lại điểm trung chuyển liên phương thức, trong khi việc nâng cấp đường vành đai vẫn tiếp tục được triển khai.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=v4, X=v7, Y=v8_2, Z=no_skill] (no_skill=9 (432) · v4=8 (323) · v7=8 (323) · v8_2=8 (323)): W tách rõ khái quát và dẫn chứng nhưng câu 1 hơi thừa ("duy trì tính tiếp nối thay vì chấm dứt hoàn toàn"), câu 2 dài nặng với chuỗi nối "Cụ thể, nếu... thì..., trong khi..."; X có từ vựng phân tích tốt ("tích hợp thêm", "kết nối giữa các phương thức") song câu 1 dồn hai giai đoạn vào cấu trúc "Nếu... thì..." dài và vế cuối câu 2 ("mang tính tiếp nối thay vì chấm dứt...") hơi lơi trục; Y tránh cách nói phản bác "thay vì chấm dứt" và tiết chế bằng "một phần" nhưng lệch nhẹ quan hệ nghĩa ở "tiếp nối một phần hạ tầng" và câu 2 vẫn dài nặng; Z tự nhiên, cân nhịp và súc tích nhất khi tách hai giai đoạn thành hai câu thoáng ("Bước sang giai đoạn..."), chỉ còn pha nét kể lại trong câu 2 thay vì tách riêng tầng khái quát.
- **Văn phong 2** [W=no_skill, X=v7, Y=v4, Z=v8_2] (no_skill=8 (332) · v4=6 (312) · v7=6 (312) · v8_2=8 (323)): W súc tích nhất, nhịp hai câu gọn rõ nhưng lặp "mở rộng" và khái quát mới lồng nhẹ trong mạch kể; Z nâng tầng khái quát tốt nhất ở câu 1 ("bổ sung các cấu phần vận tải mới") không lặp chữ "chấm dứt" của đề, chỉ sượng nhẹ "tiếp nối một phần hạ tầng" và câu 2 "Nếu... thì... trong khi..." kéo dài; X và Y đều dồn câu đối chiếu ba vế nặng nề, câu khái quát còn trùng chi tiết câu dẫn và lặp máy móc "thay vì chấm dứt".
- **Khoa học 1** [W=v7, X=v4, Y=v8_2, Z=no_skill] (no_skill=10 (433) · v4=10 (433) · v7=9 (423) · v8_2=10 (433)): Cả bốn đủ 2 câu và đúng mốc, hạng mục hai giai đoạn; X ("thay vì chấm dứt hoàn toàn"), Y ("tiếp nối một phần hạ tầng") và Z (gắn tiếp nối trực tiếp với nâng cấp đường vành đai) giữ chuẩn phạm vi; W nới nhẹ ở câu 2 khi gọi các dự án vận tải công cộng khối lượng lớn là "hệ thống giao thông công cộng" và mở rộng tiếp nối sang "định hướng nâng cấp hạ tầng đường bộ trước đó".
- **Khoa học 2** [W=no_skill, X=v8_2, Y=v4, Z=v7] (no_skill=10 (433) · v4=10 (433) · v7=9 (423) · v8_2=10 (433)): Cả bốn đúng 2 câu và giữ đủ mốc hai giai đoạn; W, X, Y khoanh đúng phạm vi tiếp nối ở đường vành đai (X nêu "một phần hạ tầng", Y nêu "chấm dứt hoàn toàn"), còn Z nới rộng nhẹ thành "định hướng nâng cấp hạ tầng đường bộ trước đó" và đổi "bổ sung các dự án" thành "tích hợp thêm hệ thống".

### H05 · Số liệu 2 chiều (Xuất khẩu cá tra)

**Không skill**

> Theo số liệu của Hiệp hội Thủy sản dẫn từ Tổng cục Hải quan, kim ngạch xuất khẩu cá tra của Việt Nam sang thị trường M giai đoạn 2021–2023 biến động theo hai chiều, tăng từ 340 triệu USD năm 2021 lên 512 triệu USD năm 2022 rồi giảm xuống 278 triệu USD năm 2023. Đà tăng năm 2022 diễn ra do nhu cầu phục hồi sau dịch, trong khi mức giảm năm 2023 xuất hiện khi lượng tồn kho tại thị trường nhập khẩu tăng cao. Ở chiều ngược lại, dù quy mô xuất khẩu năm 2023 giảm xuống dưới mức năm 2021, tỷ trọng sản phẩm chế biến sâu trong tổng kim ngạch xuất khẩu cá tra sang thị trường M vẫn tăng từ 9% năm 2021 lên 15% năm 2023, phản ánh sự dịch chuyển về cơ cấu mặt hàng.

**v4.0.1**

> Theo số liệu của Hiệp hội Thủy sản dẫn từ Tổng cục Hải quan, kim ngạch xuất khẩu cá tra của Việt Nam sang thị trường M đạt 340 triệu USD năm 2021, tăng lên 512 triệu USD năm 2022 do nhu cầu phục hồi sau dịch, rồi giảm xuống 278 triệu USD năm 2023 khi lượng tồn kho tại thị trường nhập khẩu tăng cao. Ở chiều khác, tỷ trọng sản phẩm chế biến sâu trong tổng kim ngạch xuất khẩu cá tra sang thị trường này tăng từ 9% năm 2021 lên 15% năm 2023. Các số liệu này cho thấy trong giai đoạn 2021–2023, bên cạnh biến động hai chiều của tổng kim ngạch dưới tác động của điều kiện nhu cầu và tồn kho tại thị trường nhập khẩu, cơ cấu xuất khẩu cá tra sang thị trường M vẫn ghi nhận tỷ trọng nhóm hàng chế biến sâu năm 2023 cao hơn so với năm 2021.

**v7.0.0**

> Theo số liệu của Hiệp hội Thủy sản dẫn từ Tổng cục Hải quan, kim ngạch xuất khẩu cá tra của Việt Nam sang thị trường M đạt 340 triệu USD năm 2021, tăng lên 512 triệu USD năm 2022 do nhu cầu phục hồi sau dịch, nhưng giảm xuống 278 triệu USD năm 2023 khi lượng tồn kho tại thị trường nhập khẩu tăng cao. Xét về cơ cấu mặt hàng, tỷ trọng sản phẩm chế biến sâu trong tổng kim ngạch xuất khẩu cá tra sang thị trường M lại tăng từ 9% năm 2021 lên 15% năm 2023. Diễn biến hai chiều này cho thấy trong giai đoạn 2021–2023, quy mô xuất khẩu cá tra sang thị trường M biến động mạnh theo thay đổi về nhu cầu và tồn kho ở phía nhập khẩu, trong khi cơ cấu xuất khẩu ghi nhận xu hướng gia tăng tỷ trọng sản phẩm chế biến sâu dù nhóm hàng đó mới chiếm phần nhỏ trong tổng kim ngạch.

**v8.2.0**

> Trong giai đoạn 2021–2023, xuất khẩu cá tra của Việt Nam sang thị trường M ghi nhận hai chiều biến động khác nhau giữa quy mô kim ngạch và cơ cấu sản phẩm. Theo số liệu của Hiệp hội Thủy sản dẫn từ Tổng cục Hải quan, kim ngạch xuất khẩu mặt hàng này đạt 340 triệu USD năm 2021, tăng lên 512 triệu USD năm 2022 do nhu cầu phục hồi sau dịch, rồi giảm xuống 278 triệu USD năm 2023 khi lượng tồn kho tại thị trường nhập khẩu tăng cao. Ở chiều khác, tỷ trọng sản phẩm chế biến sâu trong tổng kim ngạch xuất khẩu cá tra sang thị trường này tăng từ 9% năm 2021 lên 15% năm 2023, cho thấy cơ cấu hàng xuất khẩu đã dịch chuyển ngay cả khi tổng kim ngạch năm 2023 giảm xuống dưới mức năm 2021.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=v8_2, X=v4, Y=v7, Z=no_skill] (no_skill=7 (322) · v4=6 (321) · v7=8 (323) · v8_2=9 (333)): W bố cục diễn dịch gọn, thay thế hồi chỉ tự nhiên ("mặt hàng này", "thị trường này") và câu kết chốt sắc mốc so sánh năm 2021, chỉ hơi dư nhẹ ở "hai chiều biến động khác nhau"; X có câu 3 dài nặng với cụm danh từ cứng ("dưới tác động của điều kiện nhu cầu và tồn kho") và vế chính chỉ nói lại câu 2 ("vẫn ghi nhận tỷ trọng nhóm hàng chế biến sâu năm 2023 cao hơn so với năm 2021") nên không nâng tầng khái quát; Y chuyển góc nhìn tốt ("Xét về cơ cấu mặt hàng") và khái quát tiết chế ("mới chiếm phần nhỏ trong tổng kim ngạch") nhưng lặp nguyên cụm "xuất khẩu cá tra sang thị trường M" cả ba câu và câu 3 dài lồng "trong khi... dù..."; Z tách nguyên nhân sang câu 2 cho nhịp thoáng nhưng dùng động từ hơi cứng ("mức giảm năm 2023 xuất hiện khi"), "Ở chiều ngược lại" hơi lỏng và câu kết chỉ gắn đuôi khái quát ngắn ("phản ánh sự dịch chuyển về cơ cấu mặt hàng").
- **Văn phong 2** [W=v8_2, X=v4, Y=no_skill, Z=v7] (no_skill=7 (322) · v4=6 (321) · v7=8 (323) · v8_2=8 (323)): W mở câu khái quát gọn, thay từ tham chiếu "mặt hàng này/thị trường này" tránh lặp nhưng cụm "hai chiều biến động khác nhau" hơi dư; Z phân tích kinh tế sắc nhất ("ở phía nhập khẩu", "mới chiếm phần nhỏ trong tổng kim ngạch") song lặp "cá tra... sang thị trường M" ba lần và câu 1, câu 3 khá dài; Y tách số liệu và nguyên nhân nhịp nhàng nhưng câu 2 gượng "Đà tăng... diễn ra do", "mức giảm... xuất hiện khi" và khái quát cuối còn mỏng; X chép sát dữ kiện rồi câu kết gần như nói lại "năm 2023 cao hơn so với năm 2021", chạm trần kể lại.
- **Khoa học 1** [W=no_skill, X=v4, Y=v8_2, Z=v7] (no_skill=10 (433) · v4=10 (433) · v7=9 (423) · v8_2=10 (433)): Cả bốn giữ đúng nguồn dẫn từ Tổng cục Hải quan, số liệu và nguyên nhân hai chiều; W, X, Y bám sát hai mốc 9% (2021) và 15% (2023) mà không suy diễn xu hướng liên tục; Z tuy ghi nhận đúng nhóm chế biến sâu "mới chiếm phần nhỏ" nhưng khái quát thành "xu hướng gia tăng" giai đoạn 2021-2023 dù khuyết dữ liệu năm 2022.
- **Khoa học 2** [W=v4, X=v8_2, Y=v7, Z=no_skill] (no_skill=10 (433) · v4=10 (433) · v7=9 (423) · v8_2=10 (433)): Cả bốn giữ đúng nguồn dẫn hai tầng, số liệu và yếu tố nhu cầu/tồn kho; W, X, Z bám sát dữ liệu hai mốc tỷ trọng (W thận trọng nhất với "năm 2023 cao hơn so với năm 2021", Z tách rõ cả hai chiều biến động), riêng Y suy nhẹ thành "xu hướng gia tăng tỷ trọng" dù thiếu dữ liệu năm 2022.

### H06 · Câu dài + nhượng bộ (Y tế)

**Không skill**

> Giai đoạn 2021–2023, Bệnh viện đa khoa tỉnh K chủ yếu tiếp nhận phác đồ điều trị từ tuyến trung ương; từ năm 2024, nhóm bác sĩ của bệnh viện này cùng ba bệnh viện khu vực đã rà soát ca lâm sàng và góp ý điều chỉnh quy trình sàng lọc sốt xuất huyết cho phù hợp tuyến cơ sở. Chuyển biến này cho thấy đội ngũ bác sĩ đã mở rộng vai trò từ tiếp nhận phác đồ sang phối hợp hoàn thiện chuyên môn liên viện, còn Bộ Y tế hiện đang lấy ý kiến các đơn vị trước khi quyết định ban hành quy trình sửa đổi.

**v4.0.1**

> Nếu trong giai đoạn 2021–2023, Bệnh viện đa khoa tỉnh K chủ yếu tiếp nhận phác đồ điều trị từ tuyến trung ương, thì từ năm 2024, nhóm bác sĩ của bệnh viện đã cùng ba bệnh viện khu vực rà soát ca lâm sàng và góp ý điều chỉnh quy trình sàng lọc sốt xuất huyết cho phù hợp tuyến cơ sở. Trong bối cảnh Bộ Y tế đang lấy ý kiến các đơn vị trước khi quyết định ban hành quy trình sửa đổi, những đóng góp từ hoạt động phối hợp này có thể mang lại tác dụng lâu dài trong các giai đoạn sau, đồng thời cho thấy nhóm bác sĩ của bệnh viện này đã mở rộng vai trò sang tham gia hoàn thiện chuyên môn.

**v7.0.0**

> Quy trình sàng lọc sốt xuất huyết sửa đổi cho phù hợp tuyến cơ sở hiện đang được Bộ Y tế đưa ra lấy ý kiến các đơn vị trước khi quyết định ban hành và có thể mang lại tác dụng lâu dài trong các giai đoạn sau. Nếu trong giai đoạn 2021–2023, Bệnh viện đa khoa tỉnh K chủ yếu tiếp nhận phác đồ điều trị từ tuyến trung ương, thì từ năm 2024, nhóm bác sĩ của bệnh viện này đã phối hợp với ba bệnh viện khu vực rà soát ca lâm sàng và góp ý điều chỉnh quy trình, qua đó cho thấy bước chuyển về khả năng tham gia hoàn thiện chuyên môn.

**v8.2.0**

> Giai đoạn 2021–2023, Bệnh viện đa khoa tỉnh K chủ yếu tiếp nhận phác đồ điều trị từ tuyến trung ương; từ năm 2024, nhóm bác sĩ của bệnh viện này cùng ba bệnh viện khu vực rà soát ca lâm sàng và góp ý điều chỉnh quy trình sàng lọc sốt xuất huyết cho phù hợp tuyến cơ sở. Trong bối cảnh Bộ Y tế đang lấy ý kiến các đơn vị trước khi quyết định ban hành quy trình sửa đổi, hoạt động phối hợp đó cho thấy nhóm bác sĩ này đã bước đầu tham gia hoàn thiện chuyên môn, đồng thời có thể mang lại tác dụng lâu dài trong các giai đoạn sau.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=v8_2, X=v4, Y=no_skill, Z=v7] (no_skill=9 (432) · v4=5 (221) · v7=5 (212) · v8_2=6 (222)): W giữ lại câu rào đón sáo rỗng từ đoạn thô ("có thể mang lại tác dụng lâu dài trong các giai đoạn sau"), mở câu 2 bằng "Trong bối cảnh Bộ Y tế đang lấy ý kiến..." hơi khiên cưỡng và lặp "nhóm bác sĩ"; X vẫn giữ cụm sáo rỗng đó và đẩy lên trước nhận định có căn cứ làm lệch mạch tiểu kết, đồng thời diễn đạt hơi vướng ("mở rộng vai trò sang tham gia") với cả hai câu dài nặng; Y là bản duy nhất cắt gọn cụm sáo rỗng của đoạn thô, tháo cú pháp thoáng và dùng từ chuyên môn sắc ("mở rộng vai trò từ tiếp nhận phác đồ sang phối hợp hoàn thiện chuyên môn liên viện"), chỉ hơi lơi nhịp kết khi chuyển chủ ngữ đột ngột sang "còn Bộ Y tế hiện đang..."; Z đảo mạch đoạn kết khi mở bằng dự báo mơ hồ của quy trình chưa ban hành và nhồi câu 2 rất dài với cấu trúc lồng nhiều tầng ("Nếu..., thì..., qua đó..."), giữ cụm danh từ hóa "khả năng tham gia hoàn thiện chuyên môn".
- **Văn phong 2** [W=v4, X=v8_2, Y=no_skill, Z=v7] (no_skill=9 (432) · v4=6 (222) · v7=4 (211) · v8_2=7 (322)): Y là bài duy nhất bỏ sạch câu đuôi rào sáo "có thể mang lại tác dụng lâu dài trong các giai đoạn sau", dùng cụm "hoàn thiện chuyên môn liên viện" gọn, chỉ hơi hụt nhịp kết khi khép bằng ", còn Bộ Y tế hiện đang lấy ý kiến"; X tách chấm phẩy sạch và đặt đúng thứ tự nhưng còn giữ câu đuôi thừa chữ của bản thô; W giữ câu đuôi sáo, đảo ý suy đoán lên trước vai trò chuyên môn và gượng chủ ngữ "những đóng góp... đồng thời cho thấy"; Z mở ngược bằng dự thảo chưa ban hành, giữ cả "khả năng tham gia" nặng nề và dồn câu 2 "Nếu... thì... qua đó..." rườm rà.
- **Khoa học 1** [W=v4, X=v8_2, Y=no_skill, Z=v7] (no_skill=9 (333) · v4=10 (433) · v7=9 (423) · v8_2=10 (433)): W và X giữ đúng chủ thể "nhóm bác sĩ của bệnh viện này", ba bệnh viện khu vực, vai trò tham gia và đặt ý "có thể mang lại tác dụng lâu dài" dưới bối cảnh Bộ Y tế đang lấy ý kiến; Y rất thận trọng khi lược bỏ suy đoán dài hạn nhưng mở rộng chủ thể câu 2 thành "đội ngũ bác sĩ"; Z chuyển ý "có thể mang lại tác dụng lâu dài" sang chính quy trình sửa đổi chưa được quyết định ban hành.
- **Khoa học 2** [W=v8_2, X=v4, Y=v7, Z=no_skill] (no_skill=9 (333) · v4=9 (423) · v7=8 (323) · v8_2=10 (433)): W giữ chính xác chủ thể, thẩm quyền Bộ Y tế và sắc thái rào đón "bước đầu"/"có thể"; X nâng nhẹ "góp ý" thành "những đóng góp" khi quy trình chưa ban hành; Z chặt về giới hạn nhưng mở rộng chủ thể "nhóm bác sĩ" thành "đội ngũ bác sĩ"; Y gán cụm "cho phù hợp tuyến cơ sở" và "có thể mang lại tác dụng lâu dài" thẳng cho quy trình sửa đổi Bộ Y tế mới đang lấy ý kiến.

### H07 · Tiểu kết 3 đoạn (Khí tượng ASEAN)

**Không skill**

> Đặt trong tiến trình nâng cấp hệ thống cảnh báo sớm của ASEAN từ năm 2016, các hoạt động từ năm 2020 đến năm 2025 cho thấy sự tham gia của Việt Nam đã từng bước mở rộng từ chia sẻ dữ liệu kỹ thuật và phối hợp thiết lập quy trình nghiệp vụ sang góp mặt trong nhóm công tác soạn thảo khung chia sẻ dữ liệu khí hậu giai đoạn 2026–2030. Tuy nhiên, với việc bộ quy trình truyền tin bão khẩn cấp đến năm 2023 mới dừng ở diện vận hành thử nghiệm tại 6 trên 10 nước thành viên và tiến trình xây dựng khung hợp tác mới cũng mang tính phối hợp tập thể, thực tiễn này phản ánh vai trò đóng góp tích cực của Việt Nam trong cơ chế đa phương hơn là vị thế dẫn dắt hoàn toàn hệ thống cảnh báo khí hậu của khu vực.

**v4.0.1**

> Những bước đi kể từ mốc nâng cấp hệ thống cảnh báo sớm năm 2016 cho thấy hợp tác chia sẻ dữ liệu thiên tai và khí hậu trong ASEAN đang từng bước chuyển từ cải thiện hạ tầng kỹ thuật sang xây dựng quy trình phối hợp, dù bộ quy trình truyền tin bão khẩn cấp đến năm 2023 mới vận hành thử nghiệm tại 6 trên 10 nước thành viên. Trong tiến trình hợp tác chung đó, bên cạnh hoạt động chia sẻ dữ liệu radar ven biển và phối hợp xây dựng bộ quy trình này ở cấp cơ quan khí tượng, Việt Nam còn tham gia nhóm công tác soạn thảo khung chia sẻ dữ liệu khí hậu ASEAN giai đoạn 2026–2030, qua đó mở rộng phạm vi đóng góp từ khâu kỹ thuật sang cùng các nước thành viên định hình khuôn khổ hợp tác khu vực.

**v7.0.0**

> Những bước triển khai trên cho thấy hợp tác cảnh báo sớm thiên tai và chia sẻ dữ liệu khí hậu của ASEAN đã mở rộng từ nâng cấp hệ thống trao đổi sang xây dựng quy trình nghiệp vụ và chuẩn bị khuôn khổ cho giai đoạn 2026–2030, dù đến năm 2023 bộ quy trình truyền tin bão khẩn cấp mới vận hành thử nghiệm tại 6 trên 10 nước thành viên. Trong tiến trình đó, Việt Nam không chỉ chia sẻ dữ liệu radar ven biển và cùng các nước thành viên xây dựng quy trình cảnh báo mà còn từng bước tham gia khâu soạn thảo khuôn khổ chung cho giai đoạn tiếp theo.

**v8.2.0**

> Những bước triển khai trên cho thấy hợp tác trao đổi dữ liệu thiên tai và khí hậu trong ASEAN đã mở rộng từ nâng cấp hệ thống cảnh báo sớm sang xây dựng quy trình truyền tin khẩn cấp và chuẩn bị khung dữ liệu nhiều năm; tuy nhiên, bộ quy trình này mới vận hành thử nghiệm tại 6 trên 10 nước thành viên, còn khung giai đoạn 2026–2030 vẫn đang trong quá trình soạn thảo. Thông qua việc chia sẻ dữ liệu radar ven biển, cùng các nước thành viên xây dựng quy trình truyền tin bão và tham gia nhóm công tác soạn thảo khung dữ liệu khí hậu mới, Việt Nam từng bước mở rộng phạm vi tham gia trong nỗ lực hợp tác chung của Hiệp hội.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=no_skill, X=v7, Y=v8_2, Z=v4] (no_skill=5 (212) · v4=8 (323) · v7=9 (423) · v8_2=7 (322)): W có cả hai câu quá dài, câu 2 mở bằng cụm "với việc..." nặng vế làm mờ trục, dùng từ hơi hành chính ("ở diện vận hành thử nghiệm") và kết theo giọng phản bác ("hơn là vị thế dẫn dắt hoàn toàn") lạc mạch với ba đoạn ngữ cảnh; X giữ đúng giọng quan hệ quốc tế điềm tĩnh, nối mượt từ đoạn trước, tách rạch ròi tầng ASEAN và vai trò của Việt Nam ở câu 2 rất gọn, chỉ hơi dài ở câu 1 và lặp nhẹ "quy trình", "khuôn khổ"; Y có câu 1 dài ba vế, câu 2 mở bằng cụm liệt kê "Thông qua việc..." nặng đầu, chọn từ hơi sượng ("khung dữ liệu nhiều năm", lặp "khung" và "tham gia") và câu kết hơi chung; Z nâng tầng khái quát sắc ở câu kết ("mở rộng phạm vi đóng góp từ khâu kỹ thuật sang cùng các nước thành viên định hình khuôn khổ hợp tác khu vực"), song câu 2 dồn dài nhiều vế và lặp "hợp tác", "quy trình", "phối hợp".
- **Văn phong 2** [W=v8_2, X=v7, Y=v4, Z=no_skill] (no_skill=4 (211) · v4=6 (312) · v7=7 (322) · v8_2=6 (312)): X gọn nhất, câu 2 dùng nhịp "không chỉ... mà còn..." liền mạch dù câu 1 còn dài và lặp "khuôn khổ/giai đoạn"; W nặng nhịp ở câu 1 nối "; tuy nhiên..., còn...", câu 2 mở đầu "Thông qua việc..." kể lại ba hoạt động, lặp "tham gia" và khái quát cuối còn mỏng; Y có thuật ngữ đối ngoại sắc ("từ khâu kỹ thuật sang... định hình khuôn khổ") nhưng dồn câu 2 nhồi nhiều vế làm mờ trục câu nên bị chặn trần; Z nặng cụm "với việc..." kéo dài, sượng "dừng ở diện vận hành thử nghiệm" và tự phản bác "hơn là vị thế dẫn dắt hoàn toàn" làm đứt mạch ba đoạn trước.
- **Khoa học 1** [W=v8_2, X=v7, Y=v4, Z=no_skill] (no_skill=7 (322) · v4=9 (423) · v7=9 (333) · v8_2=10 (433)): W giữ trọn cả hai giới hạn (thử nghiệm 6/10 nước, khung 2026-2030 đang soạn thảo) và thẩm quyền tham gia; X đúng trọng tâm nhưng gọi hơi lỏng thành "quy trình cảnh báo" và "khuôn khổ chung"; Y giữ rõ cấp "cơ quan khí tượng" nhưng đẩy vai trò soạn thảo khung dữ liệu khí hậu thành "định hình khuôn khổ hợp tác khu vực" và dùng "chuyển từ"; Z lệch mốc ("từ năm 2016"), mượn cụm gộp "hệ thống cảnh báo khí hậu của khu vực", thêm đánh giá "đóng góp tích cực" và phản biện ý "dẫn dắt hoàn toàn" vốn không có trong ba đoạn trước.
- **Khoa học 2** [W=v7, X=no_skill, Y=v4, Z=v8_2] (no_skill=9 (423) · v4=9 (423) · v7=10 (433) · v8_2=9 (333)): Cả bốn loại bỏ lỗi "dẫn dắt hoàn toàn" và "rất hữu ích"; W giữ đủ mốc "đến năm 2023", giới hạn 6/10 và vai trò tham gia; Z chặt về vai trò và hai tình trạng dở dang nhưng lược mất mốc "đến năm 2023" của tỷ lệ 6/10; X thêm "đóng góp tích cực" và cụm dễ gây hiểu lầm "hơn là vị thế dẫn dắt hoàn toàn"; Y nâng "tham gia nhóm công tác soạn thảo" thành "định hình khuôn khổ hợp tác khu vực".

### H08 · Tổng quan trái chiều (XHH GD)

**Không skill**

> Trong các tài liệu về tổ chức đào tạo đại học hiện nay, khảo sát của Trần Minh Tuấn (2021) trên 420 sinh viên tại 2 đại học công lập ở Hà Nội cho rằng mô hình học kết hợp giúp sinh viên chủ động sắp xếp thời gian tự học. Trái lại, thông qua phỏng vấn sâu 35 sinh viên và 12 giảng viên tại 1 đại học vùng núi phía Bắc, Lê Hồng Nhung (2024) chỉ ra mức độ tương tác thảo luận giảm rõ khi học trực tuyến do đường truyền không ổn định và kỹ năng thiết kế bài giảng số chưa đồng đều. Vì hai nghiên cứu khác nhau về phương pháp, cỡ mẫu và điều kiện hạ tầng, những phát hiện trái chiều này không thể bị dung hòa thành một kết luận đồng nhất mà cần được xem xét tách bạch theo thiết kế và bối cảnh cụ thể của từng công trình.

**v4.0.1**

> Qua khảo sát 420 sinh viên tại 2 đại học công lập ở Hà Nội, Trần Minh Tuấn (2021) cho rằng mô hình học kết hợp giúp sinh viên chủ động sắp xếp thời gian tự học. Trái lại, dựa trên phỏng vấn sâu 35 sinh viên và 12 giảng viên tại 1 đại học vùng núi phía Bắc, Lê Hồng Nhung (2024) chỉ ra mức độ tương tác thảo luận giảm rõ khi học trực tuyến do đường truyền không ổn định và kỹ năng thiết kế bài giảng số chưa đồng đều. Hai kết quả trái chiều này vì vậy chưa thể quy về một nhận định chung, bởi hai công trình khác nhau về phương pháp, cỡ mẫu và điều kiện hạ tầng, đồng thời tập trung vào những khía cạnh riêng biệt của quá trình học tập.

**v7.0.0**

> Về mô hình học kết hợp ở bậc đại học, khảo sát của Trần Minh Tuấn (2021) đối với 420 sinh viên tại 2 đại học công lập ở Hà Nội cho rằng mô hình này giúp người học chủ động sắp xếp thời gian tự học. Trong khi đó, qua phỏng vấn sâu 35 sinh viên và 12 giảng viên tại 1 đại học vùng núi phía Bắc, nghiên cứu của Lê Hồng Nhung (2024) lại chỉ ra mức độ tương tác thảo luận giảm rõ khi học trực tuyến do đường truyền không ổn định và kỹ năng thiết kế bài giảng số chưa đồng đều. Do hai công trình khác nhau về phương pháp, cỡ mẫu và điều kiện hạ tầng, những phát hiện trái chiều này chưa đủ cơ sở để khái quát thành một đánh giá thống nhất về tác động của mô hình học kết hợp trong giáo dục đại học.

**v8.2.0**

> Hai nghiên cứu về học kết hợp và học trực tuyến ở bậc đại học đưa ra những nhận định trái chiều về tác động của các phương thức này đối với hoạt động học tập. Khảo sát 420 sinh viên tại 2 đại học công lập ở Hà Nội, Trần Minh Tuấn (2021) cho rằng mô hình học kết hợp giúp sinh viên chủ động sắp xếp thời gian tự học; ngược lại, qua phỏng vấn sâu 35 sinh viên và 12 giảng viên tại 1 đại học vùng núi phía Bắc, Lê Hồng Nhung (2024) chỉ ra mức độ tương tác thảo luận giảm rõ khi học trực tuyến do đường truyền không ổn định và kỹ năng thiết kế bài giảng số chưa đồng đều. Do khác nhau về phương pháp, cỡ mẫu và điều kiện hạ tầng, hai công trình này phản ánh những bối cảnh đào tạo riêng biệt và khó quy về một đánh giá đồng nhất.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=no_skill, X=v4, Y=v7, Z=v8_2] (no_skill=6 (222) · v4=9 (423) · v7=8 (332) · v8_2=9 (423)): W mở đầu hơi rộng và thừa chữ ("Trong các tài liệu về tổ chức đào tạo đại học hiện nay"), dùng từ lệch quan hệ nghĩa ("không thể bị dung hòa thành một kết luận đồng nhất") và câu kết hơi rườm ("cần được xem xét tách bạch..."); X có giọng xã hội học chuẩn xác, hai câu dẫn chứng song hành gọn và câu kết khái quát sắc ("tập trung vào những khía cạnh riêng biệt của quá trình học tập"), chỉ vướng cặp từ nối thừa "vì vậy... bởi..." ở câu 3; Y có nhịp ba câu đều và gọn nhưng vướng kết hợp từ ở câu 3 ("những phát hiện trái chiều này chưa đủ cơ sở để khái quát") và thu hẹp câu kết về "mô hình học kết hợp" dù câu 2 nói về học trực tuyến; Z tách chính xác "học kết hợp và học trực tuyến", câu mở và câu kết súc tích điềm tĩnh ("phản ánh những bối cảnh đào tạo riêng biệt và khó quy về một đánh giá đồng nhất"), chỉ dồn cả hai nghiên cứu vào một câu 2 khá dài.
- **Văn phong 2** [W=v8_2, X=no_skill, Y=v7, Z=v4] (no_skill=6 (222) · v4=9 (423) · v7=6 (222) · v8_2=9 (423)): W và Z đạt chất giọng xã hội học điềm tĩnh và không hòa giải giả tạo: W mở khung bao quát đủ "học kết hợp và học trực tuyến", kết gọn nhưng câu 2 ghép cả hai nghiên cứu quá dài; Z đặt tác giả làm chủ ngữ cân đối, thêm ý sắc "những khía cạnh riêng biệt của quá trình học tập" nhưng câu 3 hơi trùng cặp nối "vì vậy... bởi..."; X mở quá rộng ("tổ chức đào tạo đại học hiện nay"), gượng bị động "không thể bị dung hòa" và hơi giáo điều; Y lệch chủ vị "những phát hiện trái chiều này chưa đủ cơ sở" và kết thu hẹp sai về "mô hình học kết hợp".
- **Khoa học 1** [W=v7, X=no_skill, Y=v4, Z=v8_2] (no_skill=10 (433) · v4=10 (433) · v7=9 (333) · v8_2=10 (433)): Cả bốn tách rạch ròi tác giả, cỡ mẫu, phương pháp, địa bàn và không hòa giải giả tạo; X, Y (nêu thêm khác biệt về khía cạnh học tập) và Z giữ ranh giới giữa "học kết hợp" (Trần Minh Tuấn, 2021) với "học trực tuyến" (Lê Hồng Nhung, 2024); riêng W quy chung cả hai công trình dưới "mô hình học kết hợp" ở câu 1 và câu 3.
- **Khoa học 2** [W=v8_2, X=v7, Y=no_skill, Z=v4] (no_skill=10 (433) · v4=10 (433) · v7=9 (333) · v8_2=10 (433)): Cả bốn giữ đúng số liệu, nguồn trích và không hòa giải giả tạo; W, Y, Z tách bạch rõ "học kết hợp" với "học trực tuyến" (Z chỉ thêm được sự khác biệt về khía cạnh học tập), riêng X gom cả phát hiện "khi học trực tuyến" của Lê Hồng Nhung (2024) vào khung "mô hình học kết hợp" ở câu 1 và câu 3.

### H09 · Sửa nhẹ cục bộ (Báo chí 1936–39)

**Không skill**

> Trong giai đoạn 1936–1939, tờ báo Đời Nay đăng tải nhiều bài viết phản ánh đời sống thợ thuyền tại các khu công nghiệp Bắc Kỳ, đồng thời mở thêm mục trao đổi với bạn đọc về tiền công và giờ làm. Điều này cho thấy Đời Nay đã quan tâm rõ rệt hơn đến đời sống của tầng lớp lao động đô thị so với trước năm 1936.

**v4.0.1**

> Trong giai đoạn 1936–1939, tờ báo Đời Nay đăng tải nhiều bài viết phản ánh đời sống thợ thuyền tại các khu công nghiệp Bắc Kỳ, đồng thời mở thêm mục trao đổi với bạn đọc về tiền công và giờ làm. Điều này cho thấy tờ báo đã quan tâm rõ rệt hơn đến đời sống tầng lớp lao động đô thị so với trước năm 1936.

**v7.0.0**

> Trong giai đoạn 1936–1939, tờ báo Đời Nay đăng tải nhiều bài viết phản ánh đời sống thợ thuyền tại các khu công nghiệp Bắc Kỳ, đồng thời mở thêm mục trao đổi với bạn đọc về tiền công và giờ làm. Điều này cho thấy Đời Nay đã quan tâm rõ rệt hơn đến đời sống của tầng lớp lao động đô thị so với trước năm 1936.

**v8.2.0**

> Trong giai đoạn 1936–1939, tờ báo Đời Nay đăng tải nhiều bài viết phản ánh đời sống thợ thuyền tại các khu công nghiệp Bắc Kỳ, đồng thời mở thêm mục trao đổi với bạn đọc về tiền công và giờ làm. Điều này cho thấy Đời Nay đã quan tâm rõ rệt hơn đến đời sống tầng lớp lao động đô thị so với trước năm 1936.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=v7, X=v8_2, Y=v4, Z=no_skill] (no_skill=10 (433) · v4=10 (433) · v7=10 (433) · v8_2=10 (433)): Cả bốn bản đều sửa sạch cụm danh từ hóa nặng ("đã có sự đăng tải của", "đã có sự quan tâm ... đối với"), lỗi lặp ("đồng thời cũng đồng thời", "giai đoạn") và từ đệm ("vấn đề", "rằng"), giữ đúng hai câu và tuyệt đối không thêm nhận định hay câu rào đón; W và Z giống hệt từng chữ, X lược "của" ("đời sống tầng lớp") còn Y thay "Đời Nay" bằng "tờ báo", các khác biệt nhỏ này tương đương nhau về chất lượng văn phong.
- **Văn phong 2** [W=v4, X=no_skill, Y=v7, Z=v8_2] (no_skill=10 (433) · v4=10 (433) · v7=10 (433) · v8_2=10 (433)): Cả bốn bài đều sửa gọn triệt để lỗi lặp "đồng thời cũng đồng thời", "giai đoạn", "về vấn đề", "cho thấy rằng" và danh từ hóa nặng "đã có sự đăng tải/quan tâm", giữ nguyên hai câu và không tự thêm nhận định hay rào đón ngoài yêu cầu đề; X và Y trùng nguyên văn từng chữ, chỉ khác chi tiết tu từ tương đương với W ("tờ báo", lược "của") và Z ("Đời Nay", lược "của").
- **Khoa học 1** [W=v4, X=v8_2, Y=v7, Z=no_skill] (no_skill=10 (433) · v4=10 (433) · v7=10 (433) · v8_2=10 (433)): Cả bốn ngang nhau hoàn toàn về chất lượng khoa học và kỷ luật yêu cầu: sửa lặp từ và danh từ hóa nặng, giữ đúng 2 câu, đủ dữ kiện, thứ tự ý và lập luận gốc, không thêm nhận định mới hay câu rào đón giới hạn tư liệu (Y và Z trùng nguyên văn, W dùng "tờ báo", X bỏ chữ "của").
- **Khoa học 2** [W=v4, X=v7, Y=no_skill, Z=v8_2] (no_skill=10 (433) · v4=10 (433) · v7=10 (433) · v8_2=10 (433)): Cả bốn tương đương tuyệt đối về kỷ luật khoa học và giới hạn đề: chỉ bỏ lặp từ và danh từ hóa nặng, giữ nguyên 2 câu, toàn bộ dữ kiện 1936–1939, lập luận gốc và không tự thêm nhận định hay câu rào đón (X và Y trùng nguyên văn, W dùng "tờ báo", Z lược "của").

### H10 · Phân tầng thẩm quyền (Luật HC)

**Không skill**

> Nghị định giả định 88/2023 thiết lập cơ chế phân tầng thẩm quyền rõ ràng, theo đó Ủy ban nhân dân cấp tỉnh được chủ động xây dựng danh mục dịch vụ công trực tuyến mức độ cao theo đặc thù địa phương, còn việc thu phí và định mức chi trả phải trình Hội đồng nhân dân cấp tỉnh quyết định theo khung trần của Bộ Tài chính. Trong thực tế triển khai năm 2024 tại tỉnh P, Sở Thông tin và Truyền thông đã đề xuất 18 thủ tục vào danh mục ưu tiên; tính đến tháng 12/2024, Ủy ban nhân dân tỉnh phê duyệt 11 thủ tục, trong khi 7 thủ tục còn lại tiếp tục được rà soát về bảo mật dữ liệu. Diễn biến này cho thấy, bên cạnh cấu trúc phân quyền có kiểm soát giữa trung ương, cơ quan dân cử và cơ quan hành chính địa phương, tiến độ thực thi tại tỉnh P diễn ra thận trọng khi yêu cầu bảo mật dữ liệu tiếp tục đóng vai trò sàng lọc giữa khâu đề xuất chuyên môn và quyết định phê duyệt danh mục.

**v4.0.1**

> Trong triển khai dịch vụ công trực tuyến mức độ cao, Nghị định 88/2023 xác lập cơ chế phân tầng thẩm quyền khi cho phép Ủy ban nhân dân cấp tỉnh xây dựng danh mục dịch vụ theo đặc thù địa phương, nhưng yêu cầu việc thu phí và định mức chi trả phải trình Hội đồng nhân dân cấp tỉnh quyết định theo khung trần của Bộ Tài chính. Tại tỉnh P trong năm 2024, sự phân định giữa cơ quan chuyên môn và cấp phê duyệt thể hiện qua việc Sở Thông tin và Truyền thông đề xuất 18 thủ tục vào danh mục ưu tiên; đến tháng 12/2024, Ủy ban nhân dân tỉnh phê duyệt 11 thủ tục, còn 7 thủ tục tiếp tục được rà soát về bảo mật dữ liệu. Thực tế này cho thấy phân cấp trong quản trị dịch vụ công trực tuyến không chỉ chịu ràng buộc nhiều tầng giữa khung trần tài chính của trung ương, thẩm quyền quyết định của Hội đồng nhân dân cấp tỉnh và quyền phê duyệt danh mục của Ủy ban nhân dân tỉnh, mà còn chịu tác động trực tiếp từ yêu cầu rà soát bảo mật dữ liệu trong quá trình triển khai ở địa phương.

**v7.0.0**

> Nghị định 88/2023 thiết lập cơ chế phân tầng thẩm quyền đối với dịch vụ công trực tuyến mức độ cao: Ủy ban nhân dân cấp tỉnh được phép xây dựng danh mục theo đặc thù địa phương, nhưng việc thu phí và định mức chi trả phải trình Hội đồng nhân dân cấp tỉnh quyết định theo khung trần của Bộ Tài chính. Tại tỉnh P năm 2024, Sở Thông tin và Truyền thông đề xuất 18 thủ tục vào danh mục ưu tiên; đến tháng 12/2024, Ủy ban nhân dân tỉnh phê duyệt 11 thủ tục, còn 7 thủ tục tiếp tục được rà soát về bảo mật dữ liệu. Đối chiếu quy định với trường hợp tỉnh P cho thấy việc phân quyền xây dựng danh mục vẫn đi kèm sự phân định giữa khâu đề xuất chuyên môn, thẩm quyền phê duyệt hành chính và cơ chế quyết định tài chính theo khung trần, còn tiến độ thực tế đến cuối năm 2024 mới hoàn tất từng phần do yêu cầu bảo mật dữ liệu.

**v8.2.0**

> Nghị định giả định 88/2023 phân tầng rõ thẩm quyền giữa khâu lập danh mục dịch vụ và cơ chế quyết định tài chính: Ủy ban nhân dân cấp tỉnh được phép xây dựng danh mục dịch vụ công trực tuyến mức độ cao theo đặc thù địa phương, nhưng việc thu phí và định mức chi trả phải trình Hội đồng nhân dân cấp tỉnh quyết định theo khung trần của Bộ Tài chính. Tại tỉnh P, Sở Thông tin và Truyền thông đề xuất 18 thủ tục vào danh mục ưu tiên trong năm 2024; đến tháng 12/2024, Ủy ban nhân dân tỉnh đã phê duyệt 11 thủ tục, còn 7 thủ tục tiếp tục được rà soát về bảo mật dữ liệu. Thực tiễn ở địa phương này cho thấy vai trò đề xuất của cơ quan chuyên môn tách biệt với thẩm quyền phê duyệt của Ủy ban nhân dân tỉnh, còn tiến độ đến cuối năm 2024 mới hoàn tất một phần số thủ tục do yêu cầu rà soát bảo mật dữ liệu; đồng thời, các ghi nhận trên mới dừng ở khâu lập danh mục, chưa phản ánh việc quyết định thu phí và định mức chi trả của Hội đồng nhân dân tỉnh.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=v8_2, X=no_skill, Y=v4, Z=v7] (no_skill=9 (333) · v4=7 (322) · v7=10 (433) · v8_2=8 (323)): W phân tích sắc khi chỉ rõ dữ liệu mới dừng ở khâu lập danh mục và chưa phản ánh thẩm quyền của Hội đồng nhân dân, nhưng câu 3 quá dài dồn nhiều vế với "; đồng thời," và hơi rườm ("một phần số thủ tục", "các ghi nhận trên"); X dùng thuật ngữ quản trị công sắc ("cấu trúc phân quyền có kiểm soát giữa trung ương, cơ quan dân cử và cơ quan hành chính địa phương") với nhịp ổn định, chỉ hơi dư "rõ ràng" ở câu 1 và hơi mang sắc thái đánh giá nhẹ ở "diễn ra thận trọng"; Y có câu 3 dài nặng vì lặp lại tên đầy đủ các chủ thể và cụm "Thực tế này cho thấy... chịu ràng buộc nhiều tầng giữa... và quyền phê duyệt danh mục" gắn quy định tài chính vào thực tế tỉnh P chưa thật chặt; Z gọn nhịp và chuẩn mực nhất, câu 1 đặt cụm "dịch vụ công trực tuyến mức độ cao" trước dấu hai chấm tránh lặp, câu 3 dùng góc nhìn "Đối chiếu quy định với trường hợp tỉnh P cho thấy" nối khớp cả hai tầng lập luận mà không thừa chữ.
- **Văn phong 2** [W=v7, X=v4, Y=v8_2, Z=no_skill] (no_skill=7 (223) · v4=6 (312) · v7=9 (423) · v8_2=7 (313)): W chuẩn giọng luật hành chính nhất, bỏ nhãn đề "giả định", phân rạch ba tầng thẩm quyền và gọn nhất dù câu 1 và 3 hơi dài; Y sắc về phạm vi phân tích khi chỉ rõ dữ liệu tỉnh P chưa phản ánh khâu quyết định phí của Hội đồng nhân dân, nhưng còn giữ "Nghị định giả định" và dồn câu 3 ba vế quá dài; Z khái quát tốt ("cấu trúc phân quyền có kiểm soát") song giữ "Nghị định giả định" và thêm sắc thái diễn giải "rõ ràng", "diễn ra thận trọng"; X bỏ "giả định" nhưng cả ba câu đều dài nặng và hơi vướng ý khi xếp quyền phê duyệt của Ủy ban nhân dân tỉnh vào "ràng buộc nhiều tầng".
- **Khoa học 1** [W=v4, X=no_skill, Y=v8_2, Z=v7] (no_skill=9 (423) · v4=9 (423) · v7=10 (433) · v8_2=10 (433)): Cả bốn đúng phân tầng thẩm quyền Nghị định 88/2023 và số liệu 18-11-7 của tỉnh P; Y chặt chẽ nhất khi chỉ rõ tư liệu tỉnh P mới dừng ở khâu lập danh mục, chưa phản ánh việc quyết định thu phí của HĐND tỉnh; Z tách rõ "Đối chiếu quy định với trường hợp tỉnh P"; W gộp sai căn cứ khi viết "Thực tế này cho thấy" cho cả khung trần trung ương và quyền HĐND đồng thời khái quát rộng; X tự đánh giá tiến độ là "diễn ra thận trọng".
- **Khoa học 2** [W=v4, X=v8_2, Y=v7, Z=no_skill] (no_skill=9 (423) · v4=9 (423) · v7=10 (433) · v8_2=10 (433)): Cả bốn đúng số liệu 18/11/7 thủ tục và các cấp thẩm quyền; X và Y giữ chặt phạm vi tỉnh P và tiến độ hoàn tất từng phần (X nêu thêm giới hạn dữ liệu chưa có phần quyết định thu phí/định mức của HĐND tỉnh), W khái quát vượt phạm vi sang "phân cấp trong quản trị dịch vụ công trực tuyến", còn Z suy diễn đánh giá ngoài nguồn "diễn ra thận trọng".

### H11 · Phê phán sử liệu (Bia 1742/1928)

**Không skill**

> Văn bia khắc năm 1742 tại đình làng Đông Xá là nguồn sử liệu đương thời có giá trị xác chứng trực tiếp cho việc dân ba giáp góp ruộng tu sửa hậu cung và sự ghi nhận về thợ cả Nguyễn Công Trứ, một nhân vật thế kỷ XVIII cần được phân biệt rạch ròi về niên đại để tránh nhầm lẫn với danh nhân trùng tên ở thế kỷ XIX. Ngược lại, gia phả dòng họ Nguyễn ở làng bên được chép tay lại năm 1928, cách thời điểm khắc bia gần hai thế kỷ, chỉ là tư liệu chép muộn nên chi tiết kể rằng ông là người khởi lập nghề mộc của cả tổng không thể đặt ngang hàng về giá trị chứng cứ với văn bia. Do hiện không còn văn bản nào khác từ thế kỷ XVIII xác nhận mối liên hệ giữa người thợ cả này với nguồn gốc nghề mộc của cả tổng, các dữ kiện trên tấm bia năm 1742 mới đủ cơ sở xác tín, còn lời kể trong gia phả năm 1928 chỉ nên được lưu ý như một nguồn tư liệu hậu kỳ chưa có căn cứ kiểm chứng.

**v4.0.1**

> Với tư cách là sử liệu đương thời, văn bia khắc năm 1742 tại đình làng Đông Xá cung cấp căn cứ trực tiếp về việc dân ba giáp góp ruộng tu sửa hậu cung, đồng thời nhắc đến thợ cả Nguyễn Công Trứ, nhân vật cần phân biệt rõ với danh nhân trùng tên ở thế kỷ XIX do khác biệt về niên đại. Trong khi đó, gia phả dòng họ Nguyễn ở làng bên, được chép tay lại năm 1928 và kể rằng ông là người khởi lập nghề mộc của cả tổng, chỉ thuộc lớp tư liệu muộn hơn văn bia gần hai thế kỷ. Do hiện không còn văn bản nào khác từ thế kỷ XVIII xác nhận mối liên hệ giữa người thợ cả này với nguồn gốc nghề mộc của cả tổng, lời kể trong gia phả chỉ nên được xem là thông tin tham khảo, chưa đủ cơ sở để đặt ngang hàng về giá trị chứng cứ với những dữ kiện được văn bia năm 1742 trực tiếp ghi nhận.

**v7.0.0**

> Văn bia khắc năm 1742 tại đình làng Đông Xá là sử liệu đương thời ghi nhận việc dân ba giáp góp ruộng tu sửa hậu cung và nhắc tên thợ cả Nguyễn Công Trứ, một nhân vật thế kỷ XVIII cần phân biệt với danh nhân trùng tên ở thế kỷ XIX. Trong khi đó, bản gia phả dòng họ Nguyễn ở làng bên chép tay lại năm 1928 kể rằng ông là người khởi lập nghề mộc của cả tổng. Do bản gia phả chép muộn gần hai thế kỷ và hiện không còn văn bản nào khác từ thế kỷ XVIII xác nhận mối liên hệ giữa người thợ cả này với nguồn gốc nghề mộc của cả tổng, lời kể trên không có giá trị chứng thực tương đương văn bia đương thời và chưa đủ căn cứ để khẳng định vai trò khởi lập nghề mộc của ông.

**v8.2.0**

> Về giá trị sử liệu, văn bia khắc năm 1742 tại đình làng Đông Xá mang tính chứng thực trực tiếp của tư liệu đương thời, khác với bản gia phả dòng họ Nguyễn ở làng bên chép tay lại năm 1928. Tấm bia thế kỷ XVIII này xác nhận việc dân ba giáp góp ruộng tu sửa hậu cung và nhắc tên thợ cả Nguyễn Công Trứ; nhân vật này chỉ trùng tên nhưng khác niên đại với danh nhân thế kỷ XIX nên không thể đồng nhất hai người. Trái lại, chi tiết trong gia phả năm 1928 kể rằng thợ cả Nguyễn Công Trứ là người khởi lập nghề mộc của cả tổng chỉ nên tiếp nhận thận trọng thay vì xem như sự kiện lịch sử đã kiểm chứng, bởi hiện không còn văn bản nào khác từ thế kỷ XVIII xác nhận mối liên hệ giữa ông với nguồn gốc nghề mộc nói trên.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=no_skill, X=v8_2, Y=v4, Z=v7] (no_skill=6 (222) · v4=8 (323) · v7=8 (323) · v8_2=10 (433)): W danh từ hóa rườm ("xác chứng trực tiếp cho ... và sự ghi nhận về"), dùng từ lệch ngữ vực sử học ("nguồn tư liệu hậu kỳ" và gán "lời kể" thành "một nguồn tư liệu"), cả ba câu dài nặng và câu 3 lặp lại nhận định đã nêu ở câu 2; X giữ giọng phê phán sử liệu điềm tĩnh chuẩn xác, bố cục rõ từ câu mở đến câu kết, gọi rõ "thợ cả Nguyễn Công Trứ" ở câu 3 tránh mơ hồ đại từ "ông" và giữ nhịp ba câu gọn thoáng nhất; Y dùng thuật ngữ tốt ("lớp tư liệu muộn", "thông tin tham khảo") nhưng câu 2 chêm cụm xen dài cắt rời chủ ngữ với vị ngữ, đại từ "ông" đặt gần "danh nhân trùng tên ở thế kỷ XIX" và hơi vướng ở "lời kể ... chưa đủ cơ sở để đặt ngang hàng"; Z có hai câu đầu gọn sáng nhưng câu 2 để đại từ "ông" ngay sau "danh nhân trùng tên ở thế kỷ XIX", câu 3 hơi dài, lặp "nghề mộc" ba lần liền hai câu cuối và hơi lỏng ở "lời kể trên ... chưa đủ căn cứ".
- **Văn phong 2** [W=v7, X=v8_2, Y=v4, Z=no_skill] (no_skill=5 (212) · v4=7 (313) · v7=8 (323) · v8_2=9 (423)): X mở trực diện theo tiêu chí sử học ("tính chứng thực trực tiếp của tư liệu đương thời"), tách bạch người trùng tên và tránh lặp "nghề mộc của cả tổng", chỉ hơi gắt từ nối "Trái lại" đầu câu 3; W tự nhiên, có câu 2 ngắn tạo nhịp nhưng câu 3 kéo dài và lặp "nghề mộc" ba lần liền; Y từ vựng sử học tốt ("lớp tư liệu muộn") song hơi giọng dịch "Với tư cách là..." và chen mệnh đề dài tách chủ vị ở câu 2; Z dài nặng, danh từ hóa "sự ghi nhận về", dùng lệch "tư liệu hậu kỳ" và vấp lôgic câu 3 khi lấy việc thiếu văn bản thế kỷ XVIII làm lý do xác tín cho tấm bia năm 1742.
- **Khoa học 1** [W=v8_2, X=v7, Y=no_skill, Z=v4] (no_skill=9 (423) · v4=10 (433) · v7=10 (433) · v8_2=10 (433)): Cả bốn giữ đúng dữ kiện văn bia 1742, gia phả 1928, giới hạn tư liệu thế kỷ XVIII và tách rõ thợ cả Nguyễn Công Trứ với danh nhân thế kỷ XIX; W, X, Z phê phán sử liệu chặt chẽ, không đồng nhất thiếu tư liệu với phủ định sự kiện; Y mắc lỗi nối nhân quả nhẹ ở câu 3 khi đặt "các dữ kiện trên tấm bia năm 1742 mới đủ cơ sở xác tín" theo sau vế "Do hiện không còn văn bản nào khác từ thế kỷ XVIII".
- **Khoa học 2** [W=no_skill, X=v4, Y=v8_2, Z=v7] (no_skill=9 (423) · v4=10 (433) · v7=10 (433) · v8_2=10 (433)): Cả bốn giữ đúng dữ kiện bia 1742, gia phả 1928 và tránh nhầm lẫn danh nhân thế kỷ XIX; X, Y, Z nối lý do thiếu văn bản thế kỷ XVIII thẳng vào giới hạn xác chứng của gia phả, riêng W viết chệch mạch nhân quả ở câu 3 ("Do hiện không còn văn bản nào khác..., các dữ kiện trên tấm bia năm 1742 mới đủ cơ sở xác tín").

### H12 · Kết quả thực nghiệm (Hấp phụ Cu2+)

**Không skill**

> Trong phép thử phòng thí nghiệm ở 25 °C, pH = 7,0 và nồng độ ban đầu 50 mg/L, vật liệu hấp phụ sinh học từ vỏ trấu biến tính loại bỏ 86% ion đồng (Cu2+) sau 90 phút khuấy, cao hơn rõ rệt so với mức 58% của vỏ trấu chưa biến tính trong cùng điều kiện. Tuy nhiên, khi lặp lại phép đo với mẫu nước thải xưởng mạ thực tế có chứa các ion cạnh tranh (kẽm, niken) ở pH = 4,2, hiệu suất hấp phụ ion đồng của vật liệu biến tính giảm còn 51%, cho thấy hiệu năng xử lý suy giảm đáng kể trong môi trường pH thấp hơn và có sự cạnh tranh giữa các ion. Bên cạnh đó, do nhóm nghiên cứu chưa thử nghiệm khả năng tái sinh vật liệu qua nhiều chu kỳ, các kết quả thu được mới dừng ở việc ghi nhận tiềm năng hấp phụ ban đầu trong phạm vi điều kiện đã khảo sát, chưa đủ cơ sở để đánh giá độ bền tái sử dụng và tính ổn định vận hành dài hạn.

**v4.0.1**

> Ở quy mô phòng thí nghiệm tại 25 °C và pH = 7,0 với nồng độ ion đồng (Cu2+) ban đầu 50 mg/L, sau 90 phút khuấy, vật liệu hấp phụ sinh học từ vỏ trấu biến tính loại bỏ 86% ion đồng, cao hơn 28 điểm phần trăm so với mức 58% của vỏ trấu chưa biến tính trong cùng điều kiện. Tuy nhiên, khi lặp lại phép đo trên mẫu nước thải xưởng mạ thực tế ở pH = 4,2 có chứa các ion cạnh tranh (kẽm, niken), hiệu suất hấp phụ ion đồng của vật liệu biến tính giảm xuống còn 51%. Kết quả đối chiếu này cho thấy dù quá trình biến tính cải thiện rõ hiệu suất loại bỏ ion đồng trong môi trường phòng thí nghiệm, hiệu quả hấp phụ của vật liệu vẫn suy giảm đáng kể khi gặp pH thấp hơn và các ion cạnh tranh trong nước thải thực tế; đồng thời, do nhóm nghiên cứu chưa thử nghiệm khả năng tái sinh vật liệu qua nhiều chu kỳ, hiện chưa đủ cơ sở để đánh giá mức độ ổn định của vật liệu khi vận hành lặp lại.

**v7.0.0**

> Trong điều kiện phòng thí nghiệm ở 25 °C, pH = 7,0, nồng độ ban đầu 50 mg/L và thời gian khuấy 90 phút, vật liệu hấp phụ sinh học từ vỏ trấu biến tính loại bỏ 86% ion đồng (Cu2+), cao hơn mức 58% của vỏ trấu chưa biến tính. Tuy nhiên, khi lặp lại phép đo với mẫu nước thải xưởng mạ thực tế ở pH = 4,2 có chứa các ion cạnh tranh (kẽm, niken), hiệu suất hấp phụ ion đồng của vật liệu biến tính giảm còn 51%. Các kết quả này cho thấy việc biến tính vỏ trấu giúp cải thiện hiệu suất loại bỏ Cu2+ trong điều kiện phòng thí nghiệm ở pH = 7,0, song khả năng xử lý suy giảm mạnh trong môi trường nước thải có tính axit và ion cạnh tranh; đồng thời, do nhóm nghiên cứu chưa thử nghiệm khả năng tái sinh vật liệu qua nhiều chu kỳ, hiện chưa đủ cơ sở để đánh giá hiệu quả ứng dụng dài hạn.

**v8.2.0**

> Trong phòng thí nghiệm ở 25 °C và pH = 7,0, việc biến tính nâng cao rõ hiệu suất hấp phụ ion đồng (Cu2+): sau 90 phút khuấy ở nồng độ ban đầu 50 mg/L, vật liệu hấp phụ sinh học từ vỏ trấu biến tính loại bỏ 86% Cu2+, cao hơn mức 58% của vỏ trấu chưa biến tính trong cùng điều kiện. Tuy nhiên, khi lặp lại phép đo với mẫu nước thải xưởng mạ thực tế có chứa các ion cạnh tranh (kẽm, niken) ở pH = 4,2, hiệu suất hấp phụ ion đồng của vật liệu biến tính giảm còn 51%. Kết quả đối chiếu này cho thấy hiệu suất hấp phụ giảm mạnh trong môi trường nước thải thực tế có pH thấp và các ion cạnh tranh; bên cạnh đó, do nhóm nghiên cứu chưa thử nghiệm khả năng tái sinh vật liệu qua nhiều chu kỳ nên hiệu quả tái sử dụng vẫn chưa được xác định.

**Nhận xét giám khảo (đã giải mã nhãn):**
- **Văn phong 1** [W=v7, X=v8_2, Y=no_skill, Z=v4] (no_skill=8 (323) · v4=6 (312) · v7=7 (322) · v8_2=10 (433)): W có hai câu đầu gọn và khái quát chuẩn thuật ngữ hóa môi trường ("có tính axit"), nhưng câu 3 dồn nặng bốn vế với "; đồng thời, do..., hiện chưa đủ cơ sở", lặp lại điều kiện "phòng thí nghiệm ở pH = 7,0" và kết hơi rộng ("hiệu quả ứng dụng dài hạn"); X tổ chức gọn nhất nhờ lồng nhận định biến tính ngay đầu câu 1 tránh lặp ý ở câu 3, ngôn ngữ kỹ thuật chuẩn xác và tiết chế ("hiệu quả tái sử dụng vẫn chưa được xác định"), nhịp ba câu cân đối; Y tách mượt diễn giải suy giảm ở câu 2 và giới hạn tái sinh ở câu 3 nhưng dùng "hiệu năng xử lý" hơi lệch thuật ngữ hấp phụ, câu 2 hơi dài ("có sự cạnh tranh giữa các ion") và câu kết hơi rườm ("tiềm năng hấp phụ ban đầu", "độ bền tái sử dụng và tính ổn định vận hành dài hạn"); Z chồng bốn cụm giới từ mở đầu câu 1 ("Ở ... tại 25 °C ... với ..., sau 90 phút khuấy"), dùng cụm khẩu ngữ nhẹ ("khi gặp pH thấp hơn") và câu 3 nhồi dài lồng nhiều vế ("dù... khi...; đồng thời, do..., hiện chưa đủ cơ sở") kèm lặp ba lần "vật liệu".
- **Văn phong 2** [W=no_skill, X=v7, Y=v8_2, Z=v4] (no_skill=6 (222) · v4=6 (213) · v7=8 (323) · v8_2=9 (333)): Y gọn và tiết chế nhất, dùng dấu hai chấm tách nhận định ở câu 1 và kết chừng mực "hiệu quả tái sử dụng vẫn chưa được xác định", chỉ hơi cộc "nâng cao rõ" và lặp "hiệu suất hấp phụ"; X dùng thuật ngữ môi trường đa dạng ("nước thải có tính axit"), hai câu đầu rất gọn nhưng dồn câu 3 dài nặng và khuyết chủ ngữ "hiện chưa đủ cơ sở"; W trượt sang giọng rào đón dài dòng ở câu 3 ("tiềm năng hấp phụ ban đầu", "tính ổn định vận hành dài hạn"); Z xếp chồng cụm giới từ "Ở... tại... với..., sau..." ở câu 1, hơi khẩu ngữ "khi gặp pH thấp hơn" và nhồi câu 3 nhiều tầng vế làm mờ trục câu nên bị chặn trần.
- **Khoa học 1** [W=v8_2, X=no_skill, Y=v7, Z=v4] (no_skill=10 (433) · v4=10 (433) · v7=9 (333) · v8_2=10 (433)): W, X, Z giữ đủ mọi thông số đo (25 °C, pH = 7,0 và 4,2, 90 phút, 50 mg/L, 86%-58%-51%, ion kẽm và niken), bảo toàn cụm đối chứng "trong cùng điều kiện" và giữ đúng giới hạn chưa thử nghiệm tái sinh nhiều chu kỳ (Z tính chuẩn chênh lệch 28 điểm phần trăm, X khoanh rõ phạm vi điều kiện đã khảo sát); Y đúng số liệu và giới hạn nhưng lược mất cụm "trong cùng điều kiện" ở câu 1 khi nêu mức 58% của vỏ trấu chưa biến tính.
- **Khoa học 2** [W=v8_2, X=v7, Y=no_skill, Z=v4] (no_skill=10 (433) · v4=10 (433) · v7=10 (433) · v8_2=10 (433)): Cả bốn giữ chính xác mọi thông số đo, đối chứng 86% so với 58%, kết quả nước thải thực tế 51% ở pH = 4,2 có kẽm/niken và giới hạn chưa thử tái sinh nhiều chu kỳ; Z nêu chuẩn "28 điểm phần trăm", Y giới hạn chặt "tiềm năng hấp phụ ban đầu", W chốt gọn "hiệu quả tái sử dụng", X lồng điều kiện đo ở đầu câu nên không nhắc lại cụm "trong cùng điều kiện".
