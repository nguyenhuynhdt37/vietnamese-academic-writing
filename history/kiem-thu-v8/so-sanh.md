# Báo cáo kiểm thử ẩn danh v8 (v4 · v6 · v7 · v8.0 → v8.1 → v8.2)
Kiểm thử độc lập bằng các subagent cách ly hoàn toàn (chỉ đọc đúng thư mục phiên bản được giao và tệp đề) trên **10 đề toàn diện**: 4 đề nén 2 câu khó nhất từ đợt v7 (A–D), 4 đề mới linh hoạt độ dài (E–H), đề thực chiến ASEAN có ngữ cảnh W32–W34 (I) và đề tiểu kết ngoài ASEAN (J). Mỗi vòng chạy 4 giám khảo ẩn danh độc lập (2 Văn phong, 2 Khoa học), đảo nhãn `W, X, Y, Z` ngẫu nhiên riêng từng bài, tổng 160 lượt chấm/vòng (480 lượt chấm qua 3 vòng tinh chỉnh). Hai thang điểm tách biệt hoàn toàn, không cộng gộp.
## 1. Tiến trình tinh chỉnh qua 3 vòng kiểm thử ẩn danh
| Vòng | Ứng viên v8 | Văn phong (v4 / v6 / v7 / **v8**) | Khoa học (v4 / v6 / v7 / **v8**) | Phát hiện & điều chỉnh chính |
|---|---|---|---|---|
| Vòng 1 | v8.0.0 | 5.800 / 6.050 / 8.050 / **6.800** | 9.550 / 9.750 / 8.800 / **9.750** | Khoa học đồng hạng 1 (9,75), bộ E–H đạt 10/10, bài I Văn phong 9,00; nhưng tụt Văn phong ở 4 đề nén 2 câu (A–D: 4,50) do lặp khuôn kể dài rồi đóng đuôi *tư liệu hiện có chưa đủ căn cứ*. |
| Vòng 2 | v8.1.0 | 6.300 / 6.350 / 8.000 / **7.600** | 9.500 / 9.600 / 8.500 / **9.450** | Đảo trục đưa nhận định lên trước dẫn chứng: Văn phong nhảy vọt +0,80 (6,80 → 7,60), nhóm E–H đạt 9,00 (bài F 10/10); còn 3 lỗi nhẹ ở B (nhồi sau dấu `:`), I (kết câu 2 bằng liệt kê hoạt động) và J (giọng đáp đề). |
| Vòng 3 (Chốt) | **v8.2.0** | 5.800 / 5.850 / 7.900 / **8.050** | 9.100 / 9.250 / 8.350 / **9.500** | **Đứng hạng 1 đồng thời cả hai thang**: Văn phong **8,050** (#1) & Khoa học **9,500** (#1); nhóm E–H đạt **10,00 Khoa học**, bài thực chiến I đạt **9,50 Văn phong / 10,00 Khoa học**. |

## 2. Bảng điểm vòng chốt — Thang 1: Độ giống văn phong chuẩn (0–10)
| Bài | v4 | v6 | v7 | **v8.2** |
|---|---:|---:|---:|---:|
| A · Rác thải biển ASEAN (2 câu) | 4.00 | 5.00 | 5.50 | **7.50** |
| B · Tín chỉ ASEAN (2 câu) | 5.00 | 5.50 | 7.00 | **5.50** |
| C · Phố đi bộ (2 câu) | 6.50 | 5.00 | 7.50 | **7.00** |
| D · Hỗ trợ học nghề (2 câu) | 6.00 | 4.50 | 8.00 | **7.50** |
| E · Cứu trợ AHA ASEAN (3–4 câu) | 4.50 | 6.00 | 8.50 | **8.00** |
| F · Trường sư phạm Nam Hòa (tự do) | 7.00 | 7.50 | 8.50 | **9.50** |
| G · Khung dệt Bản Mây (3–4 câu) | 5.50 | 5.50 | 9.00 | **8.00** |
| H · Bảo tàng Đông Hải (tự do) | 5.50 | 6.00 | 10.00 | **8.50** |
| I · ASEAN ngữ cảnh W32–W34 (2 câu) | 6.00 | 6.50 | 7.50 | **9.50** |
| J · Nhà xuất bản 1986–1990 (2 câu) | 8.00 | 7.00 | 7.50 | **9.50** |
| *Cũ 2 câu (A–D)* | 5.375 | 5.000 | 7.000 | **6.875** |
| *Mới linh hoạt (E–H)* | 5.625 | 6.250 | 9.000 | **8.500** |
| *Thực chiến luận văn (I–J)* | 7.000 | 6.750 | 7.500 | **9.500** |
| *ASEAN (A, B, E, I)* | 4.875 | 5.750 | 7.125 | **7.625** |
| *Ngoài ASEAN (C, D, F, G, H, J)* | 6.417 | 5.917 | 8.417 | **8.333** |
| **Trung bình 10 bài** | **5.800** | **5.850** | **7.900** | **8.050** |
| Giám khảo 1 | 6.100 | 6.200 | 7.900 | **8.200** |
| Giám khảo 2 | 5.500 | 5.500 | 7.900 | **7.900** |

Độ nhất trí 2 giám khảo: trùng điểm tuyệt đối **13/40**, chênh trung bình **0.800**, chênh tối đa **2**.

## 3. Bảng điểm vòng chốt — Thang 2: Chất lượng khoa học (0–10)
| Bài | v4 | v6 | v7 | **v8.2** |
|---|---:|---:|---:|---:|
| A · Rác thải biển ASEAN (2 câu) | 10.00 | 9.50 | 9.00 | **8.00** |
| B · Tín chỉ ASEAN (2 câu) | 9.50 | 9.00 | 7.00 | **10.00** |
| C · Phố đi bộ (2 câu) | 10.00 | 10.00 | 8.00 | **9.00** |
| D · Hỗ trợ học nghề (2 câu) | 10.00 | 10.00 | 8.50 | **9.00** |
| E · Cứu trợ AHA ASEAN (3–4 câu) | 7.00 | 7.00 | 7.00 | **10.00** |
| F · Trường sư phạm Nam Hòa (tự do) | 9.00 | 9.00 | 9.00 | **10.00** |
| G · Khung dệt Bản Mây (3–4 câu) | 8.00 | 10.00 | 9.00 | **10.00** |
| H · Bảo tàng Đông Hải (tự do) | 10.00 | 9.00 | 9.00 | **10.00** |
| I · ASEAN ngữ cảnh W32–W34 (2 câu) | 8.50 | 9.00 | 8.00 | **10.00** |
| J · Nhà xuất bản 1986–1990 (2 câu) | 9.00 | 10.00 | 9.00 | **9.00** |
| *Cũ 2 câu (A–D)* | 9.875 | 9.625 | 8.125 | **9.000** |
| *Mới linh hoạt (E–H)* | 8.500 | 8.750 | 8.500 | **10.000** |
| *Thực chiến luận văn (I–J)* | 8.750 | 9.500 | 8.500 | **9.500** |
| *ASEAN (A, B, E, I)* | 8.750 | 8.625 | 7.750 | **9.500** |
| *Ngoài ASEAN (C, D, F, G, H, J)* | 9.333 | 9.667 | 8.750 | **9.500** |
| **Trung bình 10 bài** | **9.100** | **9.250** | **8.350** | **9.500** |
| Giám khảo 1 | 8.900 | 9.100 | 8.400 | **9.500** |
| Giám khảo 2 | 9.300 | 9.400 | 8.300 | **9.500** |

Độ nhất trí 2 giám khảo: trùng điểm tuyệt đối **34/40**, chênh trung bình **0.200**, chênh tối đa **2**.

## 4. Toàn văn bài làm và nhận xét giám khảo vòng chốt (v8.2 so với v4, v6, v7)

### Bài A · Rác thải biển ASEAN (2 câu)

**v4.0.1**

> Trong bối cảnh ASEAN thông qua Khung Hành động khu vực về rác thải nhựa biển năm 2021 nhằm hỗ trợ các nước chia sẻ quy trình giám sát, nhóm công tác kỹ thuật Việt Nam trong giai đoạn 2022–2023 đã khảo sát 12 tỉnh ven biển và đề xuất bộ tiêu chí phân loại rác tại cảng cá, qua đó thể hiện sự tham gia ở khâu chuyên môn, song Ban Thư ký ASEAN tiếp nhận tài liệu này để tham khảo chung chứ không ban hành quy chuẩn bắt buộc. Bên cạnh đó, mặc dù báo cáo cuối năm 2023 ghi nhận lượng rác thu gom tăng 18%, mức tăng này chỉ tính trên 5 cảng cá có trạm cân và chưa tách tác động mùa vụ đánh bắt, do đó chưa đủ căn cứ để suy rộng ra cả 12 tỉnh ven biển hay khẳng định đây là kết quả trực tiếp của bộ tiêu chí đề xuất và Khung Hành động khu vực.

**v6.0.0**

> Trong bối cảnh ASEAN thông qua Khung Hành động khu vực về rác thải nhựa biển năm 2021 nhằm hỗ trợ các nước chia sẻ quy trình giám sát, việc nhóm công tác kỹ thuật Việt Nam khảo sát 12 tỉnh ven biển giai đoạn 2022–2023 và đề xuất bộ tiêu chí phân loại rác tại cảng cá phản ánh đóng góp về mặt kỹ thuật của phía Việt Nam, trong khi Ban Thư ký ASEAN chỉ tiếp nhận tài liệu này để tham khảo chung chứ không ban hành quy chuẩn bắt buộc. Mặc dù báo cáo cuối năm 2023 ghi nhận lượng rác thu gom tăng 18%, mức tăng này chỉ tính trên 5 cảng cá có trạm cân và chưa tách tác động mùa vụ đánh bắt, nên chưa đủ căn cứ để khái quát cho cả 12 tỉnh ven biển hay khẳng định đây là kết quả trực tiếp của bộ tiêu chí và khuôn khổ hợp tác khu vực.

**v7.0.0**

> Như vậy, sau khi ASEAN thông qua Khung Hành động khu vực về rác thải nhựa biển năm 2021 nhằm hỗ trợ các nước chia sẻ quy trình giám sát, việc nhóm công tác kỹ thuật Việt Nam khảo sát 12 tỉnh ven biển và đề xuất bộ tiêu chí phân loại rác tại cảng cá giai đoạn 2022–2023 phản ánh sự tham gia ở khâu chuyên môn, song Ban Thư ký ASEAN chỉ tiếp nhận tài liệu này để tham khảo chung chứ không ban hành quy chuẩn bắt buộc. Ở phương diện kết quả, mức tăng 18% lượng rác thu gom mà báo cáo cuối năm 2023 ghi nhận chưa đủ căn cứ để khái quát cho cả 12 tỉnh hay quy cho bộ tiêu chí và khuôn khổ hợp tác khu vực, vì số liệu này chỉ tính trên 5 cảng cá có trạm cân và chưa tách tác động của mùa vụ đánh bắt.

**v8.2.0**

> Hợp tác môi trường giữa Việt Nam và ASEAN về rác thải nhựa biển mới dừng ở mức hỗ trợ chia sẻ và tham khảo kỹ thuật: năm 2021, Hiệp hội thông qua Khung Hành động khu vực nhằm hỗ trợ các nước chia sẻ quy trình giám sát; giai đoạn 2022–2023, nhóm công tác kỹ thuật Việt Nam khảo sát 12 tỉnh ven biển và đề xuất bộ tiêu chí phân loại rác tại cảng cá, song Ban Thư ký ASEAN chỉ tiếp nhận tài liệu này để tham khảo chung chứ không ban hành quy chuẩn bắt buộc. Dù báo cáo cuối năm 2023 ghi nhận lượng rác thu gom tăng 18%, số liệu này chỉ tính trên 5 cảng cá có trạm cân và chưa tách tác động mùa vụ đánh bắt, nên không đại diện cho toàn bộ 12 tỉnh ven biển và cũng không chứng minh hiệu quả trực tiếp của bộ tiêu chí hay Khung Hành động khu vực.

**Nhận xét ẩn danh (đã giải mã nhãn):**
- **Văn phong 1** [W=v6, X=v7, Y=v4, Z=v8_2] (v4=4 (211) · v6=6 (312) · v7=5 (212) · v8_2=8 (323)): Z nổi bật nhờ mở đầu khái quát sắc nét bằng "mới dừng ở mức hỗ trợ chia sẻ và tham khảo kỹ thuật" và dùng "Hiệp hội" tự nhiên, chỉ hơi lặp "hỗ trợ chia sẻ" và câu 1 dài; W giọng điềm tĩnh nhưng câu 1 nhồi vế với chủ ngữ danh hóa dài ("việc nhóm công tác...") và lặp "kỹ thuật"; X tách nhận định trước chứng cứ tốt ở câu 2 nhưng câu 1 nặng vế và vướng khuôn "Như vậy", "Ở phương diện kết quả", "quy cho"; Y lồng nhiều vế nặng nhất và lộ nối máy ("qua đó... song... Bên cạnh đó, mặc dù... do đó").
- **Văn phong 2** [W=v4, X=v7, Y=v8_2, Z=v6] (v4=4 (211) · v6=4 (211) · v7=6 (312) · v8_2=7 (322)): Y mở đầu bằng nhận định khái quát rõ ("mới dừng ở mức hỗ trợ chia sẻ và tham khảo kỹ thuật") và dùng "Hiệp hội" linh hoạt nhưng câu 1 còn dài dồn chi tiết sau dấu hai chấm; X đặt kết luận trước ở câu 2 ("Ở phương diện kết quả") song câu 1 nặng chủ ngữ danh hóa "việc..."; W nối vế khuôn máy ("Trong bối cảnh... qua đó... song... Bên cạnh đó, mặc dù... do đó") và Z cứng ("đóng góp về mặt kỹ thuật của phía Việt Nam"), cả hai nặng kể lại trong câu lồng nhiều vế.
- **Khoa học 1** [W=v8_2, X=v6, Y=v4, Z=v7] (v4=10 (433) · v6=9 (423) · v7=9 (423) · v8_2=8 (323)): Y chuẩn xác và trung tính tuyệt đối; X hơi thiên đánh giá với cụm đóng góp về mặt kỹ thuật, Z mở câu 2 bằng Ở phương diện kết quả dù sau đó bác suy diễn; W khái quát quá đà khi khẳng định hợp tác mới dừng ở mức hỗ trợ chia sẻ và dùng không đại diện kèm rút gọn tên Khung Hành động.
- **Khoa học 2** [W=v8_2, X=v6, Y=v7, Z=v4] (v4=10 (433) · v6=10 (433) · v7=9 (423) · v8_2=8 (323)): W rút gọn tên "Khung Hành động khu vực" và khái quát quá phạm vi khi khẳng định hợp tác "mới dừng ở mức hỗ trợ chia sẻ và tham khảo kỹ thuật" cùng "không đại diện"; Y đúng dữ kiện nhưng S2 mở bằng "Ở phương diện kết quả" hơi định khung số liệu 18% chưa tách mùa vụ như kết quả; X và Z chuẩn xác tuyệt đối mọi tên, thẩm quyền, mẫu số và giới hạn nhân quả (Z còn trung tính hơn với "tham gia ở khâu chuyên môn" và giữ nguyên tên Khung Hành động khu vực).

### Bài B · Tín chỉ ASEAN (2 câu)

**v4.0.1**

> Trong hợp tác giáo dục đại học Việt Nam và ASEAN, từ năm 2018 sáu trường đại học Việt Nam tham gia mạng lưới trao đổi tín chỉ ASEAN với cơ chế được báo cáo năm 2020 nhận định “bước đầu tạo kênh đối chiếu môn học giữa các khoa tham gia”[6], song việc triển khai một chương trình mang tên gọi tương tự tại hai trường trong nhóm này vào năm 2024 chưa đủ căn cứ để khẳng định sự kế thừa cơ chế trước đó khi hồ sơ không xác nhận có dùng lại bộ tiêu chí năm 2018 hay không. Đồng thời, ở cả hai giai đoạn, các hoạt động hợp tác này không đồng nghĩa với việc các trường được tự công nhận văn bằng, bởi hội đồng trường chỉ đề xuất danh mục học phần tương đương, còn quyền công nhận văn bằng thuộc cơ quan quản lý cấp bộ.

**v6.0.0**

> Mặc dù sáu trường đại học Việt Nam tham gia mạng lưới trao đổi tín chỉ ASEAN từ năm 2018 và báo cáo năm 2020 nhận định cơ chế này “bước đầu tạo kênh đối chiếu môn học giữa các khoa tham gia”[6], hiện chưa đủ cơ sở để khẳng định chương trình mang tên gọi tương tự được triển khai tại hai trường trong nhóm trên vào năm 2024 kế thừa trực tiếp cơ chế trước đó, vì hồ sơ không xác nhận có dùng lại bộ tiêu chí năm 2018 hay không. Bên cạnh đó, ở cả hai giai đoạn, việc hội đồng trường chỉ đề xuất danh mục học phần tương đương trong khi quyền công nhận văn bằng thuộc cơ quan quản lý cấp bộ cho thấy sự tham gia của các trường chưa mở rộng tới thẩm quyền tự công nhận văn bằng.

**v7.0.0**

> Mạng lưới trao đổi tín chỉ ASEAN với sự tham gia của sáu trường đại học Việt Nam từ năm 2018 được báo cáo năm 2020 nhận định “bước đầu tạo kênh đối chiếu môn học giữa các khoa tham gia”[6]; tuy nhiên, việc hai trường trong nhóm này triển khai một chương trình mang tên gọi tương tự vào năm 2024 chưa đủ căn cứ để khẳng định sự kế thừa cơ chế trước, vì hồ sơ không xác nhận có dùng lại bộ tiêu chí năm 2018 hay không. Ở cả hai giai đoạn, vai trò của các trường nói trên cũng chỉ dừng ở việc hội đồng trường đề xuất danh mục học phần tương đương, còn quyền công nhận văn bằng thuộc cơ quan quản lý cấp bộ.

**v8.2.0**

> Từ năm 2018, sáu trường đại học Việt Nam tham gia mạng lưới trao đổi tín chỉ ASEAN và báo cáo năm 2020 nhận định cơ chế này “bước đầu tạo kênh đối chiếu môn học giữa các khoa tham gia”[6]; tuy nhiên, việc triển khai một chương trình mang tên gọi tương tự vào năm 2024 tại hai trường trong nhóm trên không chứng minh tính kế thừa so với cơ chế trước đó, bởi hồ sơ không xác nhận có dùng lại bộ tiêu chí năm 2018 hay không. Ở cả hai giai đoạn, việc hội đồng trường chỉ đề xuất danh mục học phần tương đương còn quyền công nhận văn bằng thuộc cơ quan quản lý cấp bộ cho thấy vai trò của hội đồng trường vẫn giới hạn ở khâu đề xuất học phần, không mở rộng sang thẩm quyền tự công nhận văn bằng.

**Nhận xét ẩn danh (đã giải mã nhãn):**
- **Văn phong 1** [W=v8_2, X=v6, Y=v4, Z=v7] (v4=5 (212) · v6=6 (312) · v7=7 (322) · v8_2=5 (221)): Z gọn và sát giọng mẫu nhất nhờ câu 2 súc tích ("vai trò của các trường nói trên cũng chỉ dừng ở..."), chỉ hơi gợn "việc... triển khai... chưa đủ căn cứ"; X chọn từ chuẩn hơn W và Y nhưng câu 1 lồng nhiều vế và câu 2 ghép nối khuôn "Bên cạnh đó, ở cả hai giai đoạn"; Y câu 2 tách nhận định rõ ("không đồng nghĩa với việc...") nhưng câu 1 dài 4 vế, lặp "Việt Nam/ASEAN" và gợn "việc triển khai... chưa đủ căn cứ"; W lệch kết hợp "tính kế thừa so với" và câu 2 luẩn quẩn khi nhận định lặp lại dẫn chứng ("chỉ đề xuất... cho thấy... vẫn giới hạn ở khâu đề xuất").
- **Văn phong 2** [W=v7, X=v6, Y=v4, Z=v8_2] (v4=5 (212) · v6=5 (212) · v7=7 (322) · v8_2=6 (321)): W chia nhịp chấm phẩy thoáng và câu 2 ngắn gọn dù hơi gợn bị động "được báo cáo năm 2020 nhận định" và khái quát câu 2 còn dè dặt; Z chủ động tự nhiên ở câu 1 nhưng câu 2 lặp ý vòng tròn ("hội đồng trường chỉ đề xuất... cho thấy vai trò của hội đồng trường vẫn giới hạn ở khâu đề xuất"); X dùng "Mặc dù" lệch nhẹ quan hệ nghĩa và nhồi câu 1 dài không ngắt nhịp; Y dồn câu 1 quá dài kèm lặp "Việt Nam/ASEAN" và bị động gượng dù câu 2 nêu luận điểm gọn.
- **Khoa học 1** [W=v8_2, X=v7, Y=v4, Z=v6] (v4=9 (333) · v6=9 (423) · v7=7 (223) · v8_2=10 (433)): W giữ đúng chủ thể bị động tại hai trường, trích dẫn [6] và ranh giới thẩm quyền; Y hơi giả định khi gộp mốc 2024 vào các hoạt động hợp tác này; Z dùng chưa mở rộng tới làm hơi mềm ranh giới thẩm quyền; X đổi bị động thành hai trường triển khai và gộp vai trò của các trường với hội đồng trường.
- **Khoa học 2** [W=v6, X=v7, Y=v4, Z=v8_2] (v4=10 (433) · v6=9 (423) · v7=7 (223) · v8_2=10 (433)): X đổi chủ thể bị động "được triển khai tại hai trường" thành chủ động "hai trường trong nhóm này triển khai" và thu hẹp "vai trò của các trường" chỉ còn "hội đồng trường đề xuất"; W đúng dữ kiện và trích dẫn [6] nhưng "chưa mở rộng tới thẩm quyền tự công nhận văn bằng" hàm ý xu hướng tương lai ngoài nguồn; Y và Z chuẩn xác tuyệt đối về chủ thể, thẩm quyền, trích dẫn [6] và giới hạn hồ sơ.

### Bài C · Phố đi bộ (2 câu)

**v4.0.1**

> Tại tuyến phố đi bộ cuối tuần thí điểm, kết quả 70% hộ tăng doanh thu chỉ tính trên 30 cửa hàng đồ uống mặt tiền nên chưa đủ cơ sở để khái quát cho đa số trong tổng số 95 hộ kinh doanh nhiều ngành nghề được khảo sát, nhất là khi báo cáo quan sát thực địa ghi nhận “lượng khách vãng lai tăng mạnh vào tối thứ bảy nhưng tập trung ở hai đoạn đầu tuyến”[3]. Bên cạnh đó, mặc dù số vụ va chạm giao thông trên địa bàn phường trong ba tháng thí điểm giảm so với quý trước, việc công an phường đồng thời lập thêm chốt kiểm tra nồng độ cồn ở các tuyến giáp ranh không cho phép khẳng định phố đi bộ là nguyên nhân trực tiếp dẫn đến mức giảm này.

**v6.0.0**

> Trong số 95 hộ kinh doanh nhiều ngành nghề được khảo sát tại tuyến phố đi bộ thí điểm, kết quả 70% hộ tăng doanh thu chỉ tính trên 30 cửa hàng đồ uống mặt tiền, còn báo cáo quan sát thực địa ghi nhận “lượng khách vãng lai tăng mạnh vào tối thứ bảy nhưng tập trung ở hai đoạn đầu tuyến”[3], nên chưa thể suy rộng rằng đa số hộ kinh doanh trên toàn tuyến đều tăng doanh thu. Bên cạnh đó, mặc dù trong ba tháng thí điểm số vụ va chạm giao thông trong phường giảm so với quý trước, việc công an phường cùng thời gian này lập thêm chốt kiểm tra nồng độ cồn ở các tuyến giáp ranh không cho phép tách riêng tác động của tuyến phố đi bộ để khẳng định mô hình này trực tiếp làm giảm va chạm giao thông trên toàn phường.

**v7.0.0**

> Tại tuyến phố đi bộ thí điểm gồm 95 hộ kinh doanh nhiều ngành nghề, các dấu hiệu gia tăng hoạt động mới chỉ thể hiện ở phạm vi cục bộ chứ chưa cho phép khái quát cho đa số hộ trên tuyến: tỷ lệ 70% hộ tăng doanh thu chỉ tính trên 30 cửa hàng đồ uống mặt tiền, còn báo cáo quan sát thực địa ghi nhận “lượng khách vãng lai tăng mạnh vào tối thứ bảy nhưng tập trung ở hai đoạn đầu tuyến”[3]. Tương tự, trong ba tháng thí điểm, việc số vụ va chạm giao thông trong phường giảm so với quý trước chưa đủ cơ sở để xem là tác động trực tiếp của phố đi bộ, bởi cùng thời gian này công an phường lập thêm chốt kiểm tra nồng độ cồn ở các tuyến giáp ranh.

**v8.2.0**

> Tại một tuyến phố đi bộ thí điểm, mức tăng doanh thu và lượng khách chỉ mang tính cục bộ chứ không phản ánh mặt bằng chung của toàn tuyến: trong khảo sát gồm 95 hộ kinh doanh nhiều ngành nghề, tỷ lệ 70% hộ tăng doanh thu chỉ tính trên 30 cửa hàng đồ uống mặt tiền, còn báo cáo quan sát thực địa ghi nhận “lượng khách vãng lai tăng mạnh vào tối thứ bảy nhưng tập trung ở hai đoạn đầu tuyến”[3]. Trong ba tháng thí điểm, số vụ va chạm giao thông trong phường giảm so với quý trước, nhưng việc công an phường cùng thời gian này lập thêm chốt kiểm tra nồng độ cồn ở các tuyến giáp ranh không cho phép tách bạch nguyên nhân hay khẳng định phố đi bộ trực tiếp kéo giảm va chạm giao thông.

**Nhận xét ẩn danh (đã giải mã nhãn):**
- **Văn phong 1** [W=v8_2, X=v6, Y=v7, Z=v4] (v4=6 (222) · v6=5 (212) · v7=7 (223) · v8_2=8 (323)): W mở đầu khái quát sắc nét ("chỉ mang tính cục bộ chứ không phản ánh mặt bằng chung của toàn tuyến"), văn tự nhiên và đúng ngữ pháp, chỉ hơi gợn vị trí "cùng thời gian này" và lặp "va chạm giao thông"; Y tổ chức lập luận chặt và câu 2 gọn nhưng vướng lỗi lệch quan hệ chủ-vị "việc số vụ va chạm... giảm... chưa đủ cơ sở để xem là"; Z nối dẫn trích mượt bằng "nhất là khi" và tránh lặp bằng "mức giảm này" nhưng thiếu câu chủ đề khái quát và dùng khuôn "Bên cạnh đó, mặc dù", "trên địa bàn phường"; X kể nối đuôi rồi mới chốt "suy rộng rằng" và câu 2 nặng vế, lặp từ.
- **Văn phong 2** [W=v4, X=v8_2, Y=v7, Z=v6] (v4=7 (322) · v6=5 (212) · v7=8 (323) · v8_2=6 (222)): Y giữ giọng điềm tĩnh, đặt nhận định trước ở cả hai câu và trật tự từ tự nhiên ("bởi cùng thời gian này công an phường lập thêm") dù "các dấu hiệu gia tăng hoạt động" hơi rộng; W kết nối trích dẫn hợp lý bằng "nhất là khi" song còn khuôn nối "Bên cạnh đó, mặc dù" và cụm "trên địa bàn phường"; X khái quát tốt câu 1 ("mặt bằng chung của toàn tuyến") nhưng giữ từ báo chí "kéo giảm", chuyển câu 2 đột ngột; Z nặng kể lại, dài vế và lặp "hộ kinh doanh", "va chạm giao thông", "phường".
- **Khoa học 1** [W=v7, X=v8_2, Y=v6, Z=v4] (v4=10 (433) · v6=10 (433) · v7=8 (233) · v8_2=9 (423)): Y và Z giữ trọn mẫu số 95 hộ được khảo sát, trích dẫn [3] và ranh giới nhân quả; X vượt căn cứ khi khẳng định mức tăng doanh thu chỉ mang tính cục bộ và không phản ánh mặt bằng chung toàn tuyến thay vì chưa đủ cơ sở khái quát; W bỏ chữ khảo sát nên biến mẫu 95 hộ thành tổng số hộ của tuyến phố.
- **Khoa học 2** [W=v7, X=v4, Y=v8_2, Z=v6] (v4=10 (433) · v6=10 (433) · v7=8 (323) · v8_2=9 (423)): W nhầm mẫu khảo sát thành quy mô cả tuyến ("tuyến phố đi bộ thí điểm gồm 95 hộ") và khẳng định gia tăng "mới chỉ thể hiện ở phạm vi cục bộ"; Y giữ đúng "khảo sát gồm 95 hộ" nhưng S1 khẳng định "mức tăng doanh thu và lượng khách chỉ mang tính cục bộ" vượt căn cứ về 65 hộ còn lại; X và Z giữ chuẩn mẫu số 30/95, trích dẫn [3], thuật ngữ "doanh thu", "va chạm giao thông" và tách bạch nhân quả.

### Bài D · Hỗ trợ học nghề (2 câu)

**v4.0.1**

> Từ dữ liệu năm 2024 về 300 phiếu hỗ trợ học nghề ngắn hạn do một tỉnh phát cho lao động nông thôn, hiện chưa đủ căn cứ để khẳng định chính sách hỗ trợ này đã tạo việc làm cho phần lớn người nhận hay trực tiếp làm tăng thu nhập, bởi tỷ lệ 68% có việc làm qua khảo sát điện thoại sau ba tháng chỉ tính trên 120 người trả lời và mức tăng thu nhập bình quân của nhóm phản hồi vào quý IV trùng thời điểm khu công nghiệp lân cận mở rộng tuyển dụng cuối năm. Về mặt thẩm quyền, trung tâm dịch vụ việc làm tỉnh mới dừng ở việc tổng hợp danh sách và kiến nghị tăng mức hỗ trợ, còn quyền quyết định ngân sách thuộc hội đồng nhân dân tỉnh, do đó chưa có cơ sở để kết luận mức hỗ trợ sẽ được điều chỉnh tăng.

**v6.0.0**

> Trên tổng số 300 phiếu hỗ trợ học nghề ngắn hạn được một tỉnh phát cho lao động nông thôn trong năm 2024, tỷ lệ 68% có việc làm qua khảo sát điện thoại sau ba tháng chỉ tính trên 120 người trả lời, đồng thời mức tăng thu nhập bình quân của nhóm phản hồi vào quý IV trùng thời điểm khu công nghiệp lân cận mở rộng tuyển dụng cuối năm, nên chưa đủ căn cứ để kết luận chính sách đã tạo việc làm cho phần lớn người nhận hay trực tiếp làm tăng thu nhập của nhóm này. Về phương diện thẩm quyền, trung tâm dịch vụ việc làm tỉnh mới dừng ở việc tổng hợp danh sách và kiến nghị tăng mức hỗ trợ, còn quyền quyết định ngân sách thuộc hội đồng nhân dân tỉnh, nên trung tâm không có quyền tự điều chỉnh và hiện chưa có cơ sở để khẳng định mức hỗ trợ sẽ tăng trong năm tới.

**v7.0.0**

> Đối với 300 phiếu hỗ trợ học nghề ngắn hạn do một tỉnh phát cho lao động nông thôn trong năm 2024, dữ liệu hiện có chưa đủ cơ sở để khẳng định hiệu quả về việc làm và thu nhập ở phần lớn người nhận: tỷ lệ 68% có việc làm trong khảo sát điện thoại sau ba tháng chỉ tính trên 120 người trả lời, còn thu nhập bình quân của nhóm phản hồi tăng vào quý IV lại trùng thời điểm khu công nghiệp lân cận mở rộng tuyển dụng cuối năm. Về thẩm quyền điều chỉnh chính sách, chưa có căn cứ cho thấy mức hỗ trợ sẽ được nâng lên, bởi trung tâm dịch vụ việc làm tỉnh mới dừng ở việc tổng hợp danh sách và kiến nghị, còn quyền quyết định ngân sách thuộc hội đồng nhân dân tỉnh.

**v8.2.0**

> Các chỉ báo về việc làm và thu nhập sau khi một tỉnh phát 300 phiếu hỗ trợ học nghề ngắn hạn cho lao động nông thôn năm 2024 không đại diện cho toàn bộ người nhận và cũng không chứng minh tác động nhân quả riêng của hình thức hỗ trợ này: khảo sát điện thoại sau ba tháng ghi nhận 68% có việc làm nhưng chỉ tính trên 120 người trả lời, còn mức tăng thu nhập bình quân của nhóm phản hồi vào quý IV diễn ra cùng thời điểm khu công nghiệp lân cận mở rộng tuyển dụng cuối năm. Ở khía cạnh thẩm quyền, Trung tâm dịch vụ việc làm tỉnh mới dừng ở việc tổng hợp danh sách và kiến nghị tăng mức hỗ trợ, còn quyền quyết định ngân sách thuộc hội đồng nhân dân tỉnh; do đó, đơn vị này không thể tự điều chỉnh và kiến nghị trên cũng không bảo đảm mức hỗ trợ sẽ tăng.

**Nhận xét ẩn danh (đã giải mã nhãn):**
- **Văn phong 1** [W=v7, X=v8_2, Y=v6, Z=v4] (v4=7 (322) · v6=5 (212) · v7=8 (323) · v8_2=8 (323)): W và X cùng đạt mức cao với câu 1 nêu nhận định sắc nét trước dấu hai chấm, trong đó W có câu 2 rất gọn và nêu kết luận trước ("chưa có căn cứ cho thấy...") dù mở đầu hơi hành chính ("Đối với 300 phiếu..."), còn X sắc từ vựng kinh tế ("Các chỉ báo...", "tác động nhân quả riêng") nhưng chủ ngữ câu 1 nặng và dùng cụm khuôn "Ở khía cạnh thẩm quyền"; Z đặt nhận định trước ở câu 1 nhưng vế "bởi... và..." kéo dài không ngắt và lặp "hỗ trợ"; Y dồn dữ liệu trước rồi lặp khuôn ", nên..." ở cả hai câu, mở đầu "Trên tổng số 300 phiếu..." gượng.
- **Văn phong 2** [W=v6, X=v7, Y=v4, Z=v8_2] (v4=5 (212) · v6=4 (211) · v7=8 (323) · v8_2=7 (322)): X súc tích nhất, đặt nhận định trước ở cả hai câu với từ ngữ tự nhiên ("lại trùng thời điểm", "thẩm quyền điều chỉnh chính sách"), chỉ gợn nhẹ "chưa có căn cứ cho thấy"; Z dùng thuật ngữ sắc ("chỉ báo", "tác động nhân quả riêng") và tách nhịp hai chấm, chấm phẩy rõ nhưng câu 1 nặng chủ ngữ dài; Y đặt nhận định trước ở câu 1 song kéo câu dài không ngắt nhịp, lặp nhiều lần từ "hỗ trợ" và dùng "điều chỉnh tăng"; W dồn dẫn chứng dài ở cả hai câu, lặp đuôi "nên..." và thừa chữ ở vế kết.
- **Khoa học 1** [W=v7, X=v4, Y=v6, Z=v8_2] (v4=10 (433) · v6=10 (433) · v7=9 (432) · v8_2=9 (423)): X và Y chặt chẽ về mẫu số 120/300, phân tách trùng thời điểm với nhân quả và giới hạn thẩm quyền; Z hơi đẩy mức chắc chắn khi khẳng định không đại diện cho toàn bộ người nhận thay vì chưa đủ căn cứ khái quát; W gộp chung hiệu quả việc làm và thu nhập nên bác suy diễn nhân quả cho thu nhập và phủ nhận quyền tự tăng của trung tâm kém rõ hơn.
- **Khoa học 2** [W=v8_2, X=v4, Y=v6, Z=v7] (v4=10 (433) · v6=10 (433) · v7=8 (332) · v8_2=9 (423)): W đúng mọi dữ kiện và thẩm quyền nhưng khẳng định dứt khoát "không đại diện cho toàn bộ người nhận" hơi mạnh hơn "chưa đủ căn cứ" khi nguồn không nêu cách chọn mẫu; Z mở rộng "quyền quyết định ngân sách" thành "thẩm quyền điều chỉnh chính sách", lược tân ngữ của "kiến nghị" và tách chuỗi thời gian với nhân quả ở quý IV còn hàm ẩn; X và Y chuẩn xác tuyệt đối về mẫu số 120/300, nhân quả và thẩm quyền (Y còn khóa chặt thu nhập "của nhóm này").

### Bài E · Cứu trợ AHA ASEAN (3–4 câu)

**v4.0.1**

> Trường hợp ứng phó sau bão Sarika vào tháng 10/2025 cho thấy cơ chế phối hợp cứu trợ của Việt Nam trong ASEAN vận hành trên sự kết hợp giữa khâu chuẩn bị hậu cần, đề xuất phương án ở cấp quốc gia với khâu quyết định điều phối bằng biểu quyết đồng thuận ở cấp khu vực. Cụ thể, ngày 12/10/2025, Cục Cứu hộ Cứu nạn Việt Nam lập kho trung chuyển tại Đà Nẵng, tập kết 18 tấn viên lọc nước cùng 30 thùng bạt xanh và gửi phương án bay cứu trợ tới Trung tâm AHA, thể hiện vai trò chuẩn bị nguồn lực tại chỗ và đề xuất phương án vận chuyển của phía Việt Nam. Tiếp đó, biên bản ngày 14/10 ghi nhận lệnh xuất kho được phát hành sau phiên biểu quyết đồng thuận của Ban Điều hành Trung tâm AHA về hạn ngạch điều phối khu vực, phản ánh việc xuất hàng cứu trợ gắn liền với quyết định tập thể ở cấp khu vực thay vì chỉ dựa trên khâu chuẩn bị trong nước. Tuy nhiên, do tư liệu chỉ ghi nhận một trường hợp đơn lẻ và mới dừng ở mốc phát hành lệnh xuất kho, nhận định trên chưa thể khái quát thành quy luật chung cho mọi hoạt động cứu trợ của Việt Nam trong ASEAN, đồng thời chưa đủ cơ sở để đánh giá quá trình thực hiện chuyến bay hay hiệu quả cứu trợ trên thực tế.

**v6.0.0**

> Qua trường hợp ứng phó sau bão Sarika tháng 10/2025, cơ chế phối hợp cứu trợ của Việt Nam trong ASEAN cho thấy sự kết hợp giữa công tác chuẩn bị hậu cần và đề xuất phương án ở cấp quốc gia với thẩm quyền điều phối theo đồng thuận ở cấp khu vực. Cụ thể, ngày 12/10/2025, Cục Cứu hộ Cứu nạn Việt Nam lập kho trung chuyển tại Đà Nẵng, tập kết 18 tấn viên lọc nước cùng 30 thùng bạt xanh và gửi phương án bay cứu trợ tới Trung tâm AHA. Theo biên bản ngày 14/10, lệnh xuất kho được phát hành sau phiên biểu quyết đồng thuận của Ban Điều hành Trung tâm AHA về hạn ngạch điều phối khu vực, cho thấy khâu đưa hàng cứu trợ vào triển khai gắn với cơ chế quyết định tập thể ở cấp khu vực thay vì chỉ dựa trên sự chuẩn bị và đề xuất của cơ quan trong nước. Tuy nhiên, do tư liệu chỉ phản ánh một trường hợp đơn lẻ và mới dừng ở thời điểm phát hành lệnh xuất kho, hiện chưa đủ căn cứ để đánh giá việc triển khai phương án bay, quá trình vận chuyển và hiệu quả cứu trợ thực tế, cũng như chưa thể khái quát thành đặc điểm chung cho toàn bộ cơ chế phối hợp cứu trợ của Việt Nam trong ASEAN.

**v7.0.0**

> Trường hợp ứng phó sau bão Sarika vào tháng 10/2025 cho thấy cơ chế phối hợp cứu trợ của Việt Nam trong ASEAN phân định rõ khâu chuẩn bị hậu cần, đề xuất phương án ở cấp quốc gia với thẩm quyền quyết định tập thể ở cấp khu vực. Ngày 12/10/2025, Cục Cứu hộ Cứu nạn Việt Nam lập kho trung chuyển tại Đà Nẵng, tập kết 18 tấn viên lọc nước cùng 30 thùng bạt xanh và gửi phương án bay cứu trợ tới Trung tâm AHA. Tiếp đó, biên bản ngày 14/10 ghi nhận lệnh xuất kho được phát hành sau phiên biểu quyết đồng thuận của Ban Điều hành Trung tâm AHA về hạn ngạch điều phối khu vực. Tuy nhiên, do tư liệu chỉ phản ánh một trường hợp đơn lẻ và mới dừng ở mốc phát hành lệnh xuất kho, hiện chưa đủ cơ sở để khái quát thành mô hình chung cho hoạt động cứu trợ trong ASEAN hay đánh giá tiến độ vận chuyển và hiệu quả hỗ trợ trên thực địa.

**v8.2.0**

> Qua trường hợp ứng phó sau bão Sarika, cơ chế phối hợp cứu trợ của Việt Nam trong ASEAN thể hiện ở hai tầng hoạt động: cơ quan trong nước chuẩn bị hậu cần và gửi phương án cứu trợ, còn cấp khu vực biểu quyết đồng thuận về hạn ngạch điều phối. Ngày 12/10/2025, Cục Cứu hộ Cứu nạn Việt Nam lập kho trung chuyển tại Đà Nẵng, tập kết 18 tấn viên lọc nước cùng 30 thùng bạt xanh và gửi phương án bay cứu trợ tới Trung tâm AHA; biên bản ngày 14/10 ghi nhận lệnh xuất kho phát hành sau phiên biểu quyết đồng thuận của Ban Điều hành Trung tâm AHA về hạn ngạch điều phối khu vực. Tuy nhiên, biên bản này chỉ phản ánh trình tự thời gian giữa cuộc biểu quyết và việc phát hành lệnh, chứ không xác nhận đồng thuận của Ban Điều hành là điều kiện bắt buộc, cũng không nêu rõ chủ thể trực tiếp ban hành lệnh hay sự tham gia cụ thể của phía Việt Nam trong phiên biểu quyết. Bên cạnh đó, thông tin ghi nhận mới dừng ở khâu tập kết hàng hóa và phát hành lệnh xuất kho trong một tình huống cụ thể, nên không cho phép đánh giá quá trình thực hiện chuyến bay, hiệu quả cứu trợ thực địa hay khái quát thành quy trình chung cho các đợt ứng phó khác của Hiệp hội.

**Nhận xét ẩn danh (đã giải mã nhãn):**
- **Văn phong 1** [W=v7, X=v4, Y=v8_2, Z=v6] (v4=5 (212) · v6=6 (222) · v7=9 (333) · v8_2=8 (323)): W vượt trội về độ súc tích, luân phiên độ dài câu tự nhiên và tách bạch luận điểm, dẫn chứng, giới hạn, chỉ gợn nhẹ "phân định rõ... với..."; Y sắc sảo nhất về lập luận và từ vựng ("hai tầng hoạt động", "trình tự thời gian", "Hiệp hội") nhưng cả bốn câu đều dài và mở câu cuối bằng "Bên cạnh đó"; Z có câu 2 gọn nhưng câu 1 gượng "giữa... và... với...", câu 3 nặng cụm "khâu đưa hàng cứu trợ vào triển khai" và câu 4 quá dài; X lộ rõ khuôn máy lặp nhịp "Cụ thể... thể hiện / Tiếp đó... phản ánh" kèm cụm hơi quá tầm "quy luật chung".
- **Văn phong 2** [W=v7, X=v8_2, Y=v6, Z=v4] (v4=4 (211) · v6=6 (222) · v7=8 (332) · v8_2=8 (323)): W giữ giọng tự nhiên và nhịp bốn câu gọn sáng, nhưng câu 2–3 còn gần nguyên lời kể từ tư liệu; X sâu nhất về tầng lập luận khi tách rạch ròi giới hạn trình tự thời gian của biên bản với giới hạn phạm vi thực địa, song câu 2–4 nặng vế và hơi cụt ở "lệnh xuất kho phát hành"; Y lộ sắc thái hành chính và rườm ("công tác chuẩn bị hậu cần", "khâu đưa hàng cứu trợ vào triển khai") kèm vế "cho thấy..." câu 3 lặp lại câu 1; Z khuôn máy rõ ("Cụ thể..., thể hiện... Tiếp đó..., phản ánh..."), dùng "quy luật chung" hơi rộng và lặp luận điểm qua ba câu liền.
- **Khoa học 1** [W=v8_2, X=v4, Y=v6, Z=v7] (v4=6 (312) · v6=6 (312) · v7=7 (322) · v8_2=10 (433)): W nổi trội khi chỉ rõ biên bản 14/10 chỉ nêu trình tự thời gian sau phiên biểu quyết, không xác nhận điều kiện bắt buộc, chủ thể ban hành lệnh hay vai trò của Việt Nam; Z phóng đại thành phân định rõ thẩm quyền quyết định tập thể dù câu 3 vẫn trung thực dữ kiện; X và Y suy diễn phụ thuộc quy trình từ mốc sau với cụm gắn liền với quyết định tập thể thay vì chỉ dựa trên khâu chuẩn bị trong nước, đồng thời gọi vai trò Ban Điều hành rộng hơn tư liệu.
- **Khoa học 2** [W=v4, X=v8_2, Y=v6, Z=v7] (v4=8 (323) · v6=8 (323) · v7=7 (322) · v8_2=10 (433)): X nổi bật nhất khi giữ nguyên "biểu quyết đồng thuận về hạn ngạch điều phối" và chỉ rõ biên bản chỉ ghi trình tự thời gian chứ không xác nhận điều kiện bắt buộc, chưa nêu chủ thể phát hành lệnh hay vai trò Việt Nam trong phiên biểu quyết; W và Y đều đẩy vai trò khu vực sang "khâu quyết định điều phối"/"thẩm quyền điều phối" và suy gắn kết chức năng từ chữ "sau"; Z còn khẳng định mạnh "phân định rõ... với thẩm quyền quyết định tập thể" và chỉ nhắc lại dữ kiện rời ở S2-S3.

### Bài F · Trường sư phạm Nam Hòa (tự do)

**v4.0.1**

> Tư liệu hiện có về số 14 phố Nhà Chung chỉ xác nhận được sự tiếp nối về địa điểm và kho sách giữa giai đoạn 1956–1963 với mốc năm 1971, chứ chưa đủ căn cứ để kết luận về tính liên tục về tổ chức. Theo Sổ địa chính tỉnh Nam Hòa, Trường Sư phạm Sơ cấp Minh Tân hoạt động tại địa chỉ này từ năm 1956 đến năm 1963, có dãy nhà ngói đỏ ba gian và giếng đá cổ trước khi tạm ngừng do sơ tán. Năm 1971, Trường Trung học Sư phạm Nam Hòa mở tại đúng địa chỉ trên và sử dụng lại kho sách cũ, nhưng Quyết định 48/QĐ-UB chỉ giao biên chế năm 1971, trong khi hồ sơ tổ chức giai đoạn 1964–1970 đã thất lạc. Khoảng trống tư liệu ấy khiến hiện chưa thể làm rõ diễn biến tại địa điểm này trong thời gian 1964–1970, việc các công trình cũ có còn được sử dụng vào năm 1971 hay không, cũng như khẳng định mối quan hệ kế thừa trực tiếp về mặt tổ chức giữa Trường Sư phạm Sơ cấp Minh Tân và Trường Trung học Sư phạm Nam Hòa.

**v6.0.0**

> Các tư liệu hiện có về số 14 phố Nhà Chung cho thấy giữa hai thời kỳ hoạt động sư phạm tại đây có sự tiếp nối về địa điểm và kho sách, song chưa đủ căn cứ để kết luận về tính liên tục của tổ chức. Theo Sổ địa chính tỉnh Nam Hòa, trong giai đoạn 1956–1963, Trường Sư phạm Sơ cấp Minh Tân hoạt động tại địa chỉ này, có dãy nhà ngói đỏ ba gian và giếng đá cổ, trước khi tạm ngừng do sơ tán. Đến năm 1971, Trường Trung học Sư phạm Nam Hòa mở tại đúng địa chỉ trên và dùng lại kho sách cũ. Tuy nhiên, do Quyết định 48/QĐ-UB chỉ giao biên chế năm 1971 trong khi hồ sơ tổ chức giai đoạn 1964–1970 đã thất lạc, hiện chưa thể xác định Trường Trung học Sư phạm Nam Hòa có trực tiếp kế thừa về mặt tổ chức từ Trường Sư phạm Sơ cấp Minh Tân hay không, cũng như chưa rõ tình trạng hoạt động và hiện trạng cơ sở vật chất trong khoảng thời gian thiếu tư liệu này.

**v7.0.0**

> Theo Sổ địa chính tỉnh Nam Hòa, Trường Sư phạm Sơ cấp Minh Tân hoạt động tại số 14 phố Nhà Chung trong giai đoạn 1956–1963 trước khi tạm ngừng do sơ tán. Đến năm 1971, Trường Trung học Sư phạm Nam Hòa mở tại đúng địa chỉ trên và dùng lại kho sách cũ. Tuy nhiên, Quyết định 48/QĐ-UB chỉ giao biên chế năm 1971, còn hồ sơ tổ chức giai đoạn 1964–1970 đã thất lạc. Hiện trạng tư liệu này chỉ cho phép xác nhận điểm chung về địa điểm và việc cơ sở năm 1971 sử dụng lại kho sách trước đó, chứ chưa đủ căn cứ để khẳng định tính liên tục về tổ chức giữa hai thời kỳ.

**v8.2.0**

> Các ghi chép hiện còn về hai thời kỳ tại số 14 phố Nhà Chung chỉ xác nhận sự trùng khớp về địa điểm và việc dùng lại kho sách cũ, chứ chưa chứng minh được quan hệ kế thừa về mặt tổ chức. Theo Sổ địa chính tỉnh Nam Hòa, Trường Sư phạm Sơ cấp Minh Tân hoạt động tại địa chỉ này trong giai đoạn 1956–1963, có dãy nhà ngói đỏ ba gian và giếng đá cổ trước khi tạm ngừng do sơ tán. Đến năm 1971, Trường Trung học Sư phạm Nam Hòa mở tại đúng địa chỉ trên và dùng lại kho sách cũ. Tuy nhiên, Quyết định 48/QĐ-UB chỉ giao biên chế năm 1971 trong khi hồ sơ tổ chức giai đoạn 1964–1970 đã thất lạc; hai giới hạn tư liệu đó không cho phép xác định mối liên hệ tổ chức trực tiếp giữa hai cơ sở sư phạm này.

**Nhận xét ẩn danh (đã giải mã nhãn):**
- **Văn phong 1** [W=v4, X=v8_2, Y=v6, Z=v7] (v4=8 (323) · v6=8 (323) · v7=8 (332) · v8_2=10 (433)): X đạt chuẩn mực sử học với giọng điềm tĩnh, từ chọn đắt ("Các ghi chép hiện còn", "sự trùng khớp về địa điểm", "hai giới hạn tư liệu đó"), nhịp câu biến hóa tự nhiên và khép đoạn gọn sắc; W có cụm chuyển tự nhiên "Khoảng trống tư liệu ấy" nhưng câu 1 lặp giới từ ("về tính liên tục về tổ chức") và câu cuối dài; Y mở đoạn sạch hơn W nhưng câu cuối kéo dài nặng vế và lặp cả hai tên trường lẫn "tình trạng... hiện trạng"; Z súc tích, quy nạp rõ nhưng kể ba câu dữ kiện liên tiếp và hơi gợn lặp âm "điểm chung về địa điểm".
- **Văn phong 2** [W=v6, X=v4, Y=v8_2, Z=v7] (v4=6 (222) · v6=7 (322) · v7=9 (432) · v8_2=9 (432)): Y viết chuẩn giọng sử học, dùng từ chính xác ("sự trùng khớp về địa điểm", "hai giới hạn tư liệu đó") và nhịp câu biến hóa gọn, chỉ hơi lặp ý giới hạn tổ chức giữa câu 1 và câu 4; Z súc tích, không lặp từ ("Hiện trạng tư liệu này", "sử dụng lại kho sách trước đó") nhưng ba câu đầu thiên về kể nối tiếp trước khi nâng tầng ở câu 4; W có câu 4 quá dài và lặp tên đầy đủ hai trường kèm từ "tiếp nối" hơi nhẹ ranh giới; X lặp giới từ "về... về...", gượng ở "khiến hiện chưa thể" và dùng "Khoảng trống tư liệu ấy" chưa bao trọn Quyết định 48/QĐ-UB.
- **Khoa học 1** [W=v6, X=v8_2, Y=v7, Z=v4] (v4=9 (423) · v6=9 (423) · v7=9 (333) · v8_2=10 (433)): X chuẩn xác nhất với cụm trùng khớp về địa điểm và việc dùng lại kho sách cũ cùng hai giới hạn tư liệu đó và giữ đủ chi tiết nhà ngói, giếng đá; Y chuẩn mực suy luận nhưng bỏ sót chi tiết dãy nhà ngói đỏ ba gian và giếng đá cổ; W và Z đủ dữ kiện và nêu thêm khoảng trống 1964–1970 song dùng cụm sự tiếp nối về địa điểm và kho sách hơi gợi tính liên tục vượt chứng cứ, riêng Z còn gọi Quyết định 48/QĐ-UB chung vào khoảng trống tư liệu.
- **Khoa học 2** [W=v7, X=v8_2, Y=v4, Z=v6] (v4=9 (423) · v6=9 (423) · v7=9 (333) · v8_2=10 (433)): X giữ đủ mọi chi tiết gồm nhà ngói đỏ ba gian, giếng đá cổ, Quyết định 48/QĐ-UB và diễn đạt chuẩn xác "sự trùng khớp về địa điểm và việc dùng lại kho sách cũ"; W bỏ sót chi tiết nhà ngói đỏ ba gian và giếng đá cổ nhưng giữ kỷ luật chứng cứ chặt; Y và Z đủ dữ kiện và khai thác kỹ khoảng trống 1964-1970, song dùng "sự tiếp nối về địa điểm và kho sách" hơi đẩy nhẹ mức chắc chắn qua giai đoạn 8 năm khuyết hồ sơ.

### Bài G · Khung dệt Bản Mây (3–4 câu)

**v4.0.1**

> Quá trình chuyển giao kỹ thuật dệt tại Hợp tác xã Dệt Bản Mây năm 2024 mang lại mức tăng rõ rệt về sản lượng nhưng đồng thời đặt ra sự đánh đổi đối với đặc tính thủ công truyền thống. Cụ thể, việc lắp 12 khung dệt bán tự động thay khung gỗ mít cũ bên suối Nậm Pồ đã giúp hợp tác xã nâng sản lượng lên gấp ba lần. Tuy nhiên, các phát biểu tại tọa đàm năm 2024 cho thấy những đánh giá không đồng nhất: trong khi thợ trẻ Hà Văn Kiên cho rằng khung mới giúp giữ đều khổ vải để kịp đơn hàng, nghệ nhân Lò Thị Vân lại nêu: "Máy dập nhanh làm mất độ phồng sợi chàm" (Biên bản tọa đàm Bản Mây, 2024, tr. 7). Dù hai quan điểm trên phản ánh sự khác biệt về ưu tiên giữa yêu cầu đáp ứng tiến độ đơn hàng với việc giữ gìn chất cảm truyền thống của sợi chàm, tư liệu hiện có mới dừng ở kết quả sản lượng năm 2024 và ý kiến của hai cá nhân, nên chưa đủ căn cứ để kết luận về mức độ đồng thuận của các thợ dệt khác, mức độ đón nhận của thị trường hay khái quát ra ngoài phạm vi Hợp tác xã Dệt Bản Mây.

**v6.0.0**

> Việc Hợp tác xã Dệt Bản Mây lắp 12 khung dệt bán tự động thay khung gỗ mít cũ bên suối Nậm Pồ trong năm 2024 đã nâng sản lượng gấp ba, nhưng đồng thời làm nảy sinh những đánh giá khác nhau giữa mục tiêu nâng cao năng suất và yêu cầu giữ đặc tính vải truyền thống. Ở phương diện sản xuất, thợ trẻ Hà Văn Kiên nói rằng khung mới giữ đều khổ vải để kịp đơn hàng (Biên bản tọa đàm Bản Mây, 2024, tr. 4). Trong khi đó, ở phương diện chất liệu, nghệ nhân Lò Thị Vân nêu: "Máy dập nhanh làm mất độ phồng sợi chàm" (Biên bản tọa đàm Bản Mây, 2024, tr. 7). Tuy nhiên, do tư liệu hiện có mới ghi nhận mức tăng sản lượng trong năm 2024 cùng phát biểu của hai cá nhân tại một cuộc tọa đàm, hiện chưa đủ căn cứ để kết luận về mức độ đồng thuận của các thợ dệt khác trong hợp tác xã, hiệu quả tiêu thụ sản phẩm hay tác động lâu dài của việc chuyển giao kỹ thuật này.

**v7.0.0**

> Năm 2024, Hợp tác xã Dệt Bản Mây lắp 12 khung dệt bán tự động thay khung gỗ mít cũ và nâng sản lượng lên gấp ba lần. Tại tọa đàm Bản Mây cùng năm, nếu thợ trẻ Hà Văn Kiên cho biết khung mới giữ đều khổ vải để kịp đơn hàng, thì nghệ nhân Lò Thị Vân lại nêu: "Máy dập nhanh làm mất độ phồng sợi chàm" (Biên bản tọa đàm Bản Mây, 2024, tr. 7). Những dữ kiện này cho thấy đợt chuyển giao kỹ thuật tại hợp tác xã đã tạo bước tăng rõ về sản lượng và được nhìn nhận thuận lợi cho yêu cầu quy cách, tiến độ đơn hàng, song đồng thời làm nảy sinh lo ngại về việc suy giảm đặc tính thủ công của sợi chàm. Tuy nhiên, do tư liệu mới dừng ở mức tăng sản lượng và hai ý kiến cá nhân, hiện chưa đủ căn cứ để khái quát mức độ đồng thuận trong hợp tác xã hay đánh giá tác động lâu dài của việc thay đổi khung dệt này.

**v8.2.0**

> Việc chuyển giao kỹ thuật dệt tại Hợp tác xã Dệt Bản Mây năm 2024 làm tăng rõ rệt sản lượng, song đồng thời bộc lộ những đánh giá trái chiều giữa yêu cầu sản xuất với đặc tính thủ công của sợi vải. Bên suối Nậm Pồ, hợp tác xã đã lắp 12 khung dệt bán tự động thay khung gỗ mít cũ, nâng sản lượng lên gấp ba. Tại tọa đàm năm 2024, nếu thợ trẻ Hà Văn Kiên cho rằng khung mới giúp giữ đều khổ vải để kịp đơn hàng, thì nghệ nhân Lò Thị Vân lại nhận xét: "Máy dập nhanh làm mất độ phồng sợi chàm" (Biên bản tọa đàm Bản Mây, 2024, tr. 7). Tuy nhiên, những ghi nhận này mới dừng ở mức tăng sản lượng ngay trong năm lắp đặt cùng hai ý kiến cá nhân tại một hợp tác xã, nên chưa cho phép đánh giá tác động lâu dài đối với chất lượng vải hay khái quát cho các cơ sở dệt thủ công khác.

**Nhận xét ẩn danh (đã giải mã nhãn):**
- **Văn phong 1** [W=v8_2, X=v6, Y=v7, Z=v4] (v4=6 (312) · v6=5 (212) · v7=9 (333) · v8_2=8 (233)): Y tự nhiên và chuẩn quan hệ nghĩa nhất, tổ chức quy nạp chặt ("Những dữ kiện này cho thấy...") với nhịp câu gọn, chỉ hơi nhẹ ở "tạo bước tăng rõ"; W nhịp câu đẹp và lập luận sắc nhưng câu 1 lệch nhẹ quan hệ nghĩa ở cụm "đánh giá trái chiều giữa yêu cầu sản xuất với đặc tính thủ công"; Z có câu mở đầu đắt ("đặt ra sự đánh đổi") nhưng câu cuối dồn quá dài, lặp ý bằng vế "Dù..." và lặp "mức độ"; X lộ khuôn máy song song "Ở phương diện sản xuất... Trong khi đó, ở phương diện chất liệu", dùng từ khẩu ngữ "nói rằng" và lặp lỗi "đánh giá khác nhau giữa mục tiêu... và yêu cầu".
- **Văn phong 2** [W=v8_2, X=v7, Y=v6, Z=v4] (v4=5 (212) · v6=6 (222) · v7=9 (333) · v8_2=8 (233)): X nổi bật nhờ lối quy nạp sát mẫu ("Những dữ kiện này cho thấy..."), diễn đạt chuẩn quan hệ nghĩa và nhịp câu cân đối, chỉ gợn rất nhẹ "được nhìn nhận thuận lợi cho"; W gọn nhịp và bố cục sắc nhưng lệch nhẹ kết hợp từ ở câu 1 ("đánh giá trái chiều giữa yêu cầu sản xuất với đặc tính thủ công"); Y mắc lỗi kết hợp từ tương tự ("đánh giá khác nhau giữa mục tiêu... và yêu cầu"), lặp khung mở câu "Ở phương diện..." và dùng "nói rằng"; Z khuôn máy chuỗi nối ("Cụ thể... Tuy nhiên... Dù..."), dùng từ "chất cảm" lệch giọng học thuật và nhồi câu kết rất dài lặp lại ý hai quan điểm.
- **Khoa học 1** [W=v6, X=v4, Y=v7, Z=v8_2] (v4=8 (323) · v6=10 (433) · v7=9 (333) · v8_2=10 (433)): W và Z tách rạch ròi sản lượng tăng gấp ba với hai đánh giá cá nhân, giữ đúng lời trích kèm chú thích tr. 7 và địa danh suối Nậm Pồ, riêng W dẫn thêm chú thích tr. 4 và nêu đủ giới hạn đồng thuận nội bộ; Y tách nguồn chặt nhưng bỏ sót chi tiết bên suối Nậm Pồ; X trộn ý kiến nghệ nhân Lò Thị Vân thành nhận định hiển nhiên của tác giả ở câu đầu với cụm đặt ra sự đánh đổi đối với đặc tính thủ công truyền thống.
- **Khoa học 2** [W=v7, X=v4, Y=v8_2, Z=v6] (v4=8 (323) · v6=10 (433) · v7=9 (333) · v8_2=10 (433)): W bỏ sót chi tiết địa điểm "bên suối Nậm Pồ" dù tách bạch tốt thực kiện và ý kiến; X trộn ý kiến cá nhân Lò Thị Vân thành khẳng định ở S1 ("đặt ra sự đánh đổi đối với đặc tính thủ công truyền thống") và diễn giải thêm "sự khác biệt về ưu tiên" ở S4; Y và Z đủ mọi chi tiết, giữ nguyên lời trích kèm chú thích tr. 7, tách bạch sản lượng với đánh giá trái chiều và nêu rõ giới hạn (Z còn dẫn thêm chú thích tr. 4).

### Bài H · Bảo tàng Đông Hải (tự do)

**v4.0.1**

> Mức chênh lệch giữa con số 42.000 năm 2023 và 96.000 năm 2024 trong báo cáo của Bảo tàng Mỹ thuật Đông Hải chưa thể được diễn giải là mức tăng tương ứng về số người tham quan thực tế, bởi dữ liệu hai năm không đồng nhất về đơn vị đo và phạm vi không gian. Nếu báo cáo năm 2023 chỉ thống kê 42.000 người mua vé định danh vào tòa trưng bày chính và chưa tính vườn tượng ngoài trời, thì báo cáo năm 2024 ghi nhận 96.000 lượt khách trên toàn khuôn viên gồm tòa chính, vườn tượng mở tự do và phòng chuyên đề, đếm theo mỗi lần quét cổng từ. Sự mở rộng không gian thống kê cùng thay đổi trong cách đếm này làm mất cơ sở đối chiếu trực tiếp, thể hiện rõ qua việc riêng 2.500 hội viên thẻ năm đã quét cổng 21.000 lần, chiếm gần 22% tổng số lượt năm 2024. Do đó, dù số liệu năm 2024 được ghi nhận sau đợt sơn lại mặt tiền vàng nhạt, nguồn dữ liệu hiện có chưa đủ căn cứ để xác định lượng khách thực tế vào tòa trưng bày chính đã biến động ra sao hay quy kết tác động thu hút khách cho đợt sơn lại này, khi thiếu số liệu đối chiếu theo cùng đơn vị định danh và cùng phạm vi không gian giữa hai năm.

**v6.0.0**

> Sự gia tăng về con số thống kê từ 42.000 năm 2023 lên 96.000 năm 2024 trong các báo cáo của Bảo tàng Mỹ thuật Đông Hải không thể được diễn giải trực tiếp như mức tăng tương ứng về số người tham quan, do hai kỳ báo cáo không đồng nhất về đơn vị đo và phạm vi không gian. Nếu báo cáo năm 2023 thống kê 42.000 người mua vé định danh vào tòa trưng bày chính và chưa tính vườn tượng ngoài trời, thì báo cáo năm 2024 ghi nhận 96.000 lượt khách trên toàn khuôn viên gồm tòa chính, vườn tượng mở tự do và phòng chuyên đề, tính theo mỗi lần quét cổng từ. Sự thay đổi trong cách thống kê năm 2024 vừa mở rộng phạm vi sang các khu vực chưa được tính ở năm 2023, trong đó có vườn tượng mở tự do, vừa tính lặp nhiều lần quét cổng của cùng một cá nhân, thể hiện rõ ở trường hợp 2.500 hội viên thẻ năm đã quét cổng 21.000 lần (bình quân 8,4 lần mỗi người, chiếm gần 22% tổng số lượt). Do thiếu số liệu được thống kê theo cùng một đơn vị và phạm vi cho cả hai năm, hiện chưa đủ căn cứ để xác định số người tham quan thực tế tại tòa trưng bày chính hay toàn khuôn viên đã tăng giảm ở mức nào, cũng như không thể xác lập mối liên hệ nhân quả giữa đợt sơn lại mặt tiền vàng nhạt với sự thay đổi của con số báo cáo.

**v7.0.0**

> Con số 42.000 năm 2023 và 96.000 năm 2024 của Bảo tàng Mỹ thuật Đông Hải không thể so sánh trực tiếp, do hai kỳ báo cáo thay đổi cả phạm vi thống kê lẫn đơn vị tính. Năm 2023, bảo tàng thống kê 42.000 người mua vé định danh vào tòa trưng bày chính, chưa tính vườn tượng ngoài trời. Sang năm 2024, báo cáo lại ghi nhận 96.000 lượt khách trên toàn khuôn viên gồm tòa chính, vườn tượng mở tự do và phòng chuyên đề theo mỗi lần quét cổng từ, trong đó riêng 2.500 hội viên thẻ năm đã quét cổng 21.000 lần. Cách tính mới vì vậy vừa mở rộng diện bao phủ sang các khu vực ngoài tòa chính, vừa cộng dồn các lượt quét lặp lại của cùng một người, khiến tổng lượt quét cao hơn đáng kể so với số người tham quan thực tế. Khi chưa có số liệu năm 2024 tách riêng người mua vé định danh vào tòa trưng bày chính, hiện chưa đủ căn cứ để xác định lượng khách thực tế tăng hay giảm, càng không thể quy kết mức chênh lệch này cho đợt sơn lại mặt tiền.

**v8.2.0**

> Số liệu tham quan hai năm 2023–2024 trong báo cáo của Bảo tàng Mỹ thuật Đông Hải không cho phép xác định lượng khách thực tế đã tăng hay giảm, bởi cả đơn vị đo lẫn phạm vi thống kê đều thay đổi giữa hai kỳ. Báo cáo năm 2023 chỉ thống kê 42.000 người mua vé định danh vào tòa trưng bày chính, chưa tính vườn tượng ngoài trời. Sau đợt sơn lại mặt tiền vàng nhạt, báo cáo năm 2024 ghi nhận 96.000 lượt khách đếm theo mỗi lần quét cổng từ trên toàn khuôn viên gồm tòa chính, vườn tượng mở tự do và phòng chuyên đề; riêng 2.500 hội viên thẻ năm đã quét cổng 21.000 lần. Chênh lệch bề mặt giữa hai con số vì thế chịu ảnh hưởng đồng thời từ việc tính lặp nhiều lượt quét của cùng một người và mở rộng không gian thống kê sang vườn tượng mở tự do cùng phòng chuyên đề, nên không phản ánh chiều tăng hay giảm thực tế của lượng khách và càng không cho phép gán biến động số liệu cho đợt sơn lại mặt tiền.

**Nhận xét ẩn danh (đã giải mã nhãn):**
- **Văn phong 1** [W=v6, X=v7, Y=v4, Z=v8_2] (v4=6 (312) · v6=6 (213) · v7=10 (433) · v8_2=8 (323)): X xuất sắc toàn diện nhờ giọng Việt tự nhiên, từ vựng sắc ("diện bao phủ", "cộng dồn các lượt quét lặp lại", "càng không thể quy kết"), nhịp năm câu gọn gàng và tách rõ cơ chế đội số liệu với giới hạn nhân quả; Z chặt chẽ, sắc từ ("Chênh lệch bề mặt", "gán biến động số liệu cho") nhưng câu cuối dài và lặp tên khu vực vừa nêu; Y có câu 3 gọn nhưng câu 1 hơi văn dịch ("chưa thể được diễn giải là") và câu cuối lồng nhiều tầng "Do đó, dù..., ..., khi..."; W nặng văn dịch ("không thể được diễn giải trực tiếp như", "số liệu được thống kê") và bốn câu đều dài nặng.
- **Văn phong 2** [W=v8_2, X=v6, Y=v4, Z=v7] (v4=5 (212) · v6=6 (213) · v7=10 (433) · v8_2=9 (423)): Z đạt chuẩn toàn diện với giọng tự nhiên, nhịp năm câu thoáng rõ ("diện bao phủ", "cộng dồn các lượt quét lặp lại") và tách rạch ròi tầng phân tích cơ chế lệch số với giới hạn kết luận; W dùng từ sắc ("Chênh lệch bề mặt", "gán biến động số liệu") nhưng câu 4 hơi nặng và lặp lại cụm "vườn tượng mở tự do cùng phòng chuyên đề"; X cấu trúc lập luận rõ song lộ văn dịch bị động ("không thể được diễn giải trực tiếp như"), danh hóa nặng và bốn câu dài đều nhau; Y cũng vướng bị động "chưa thể được diễn giải là", gộp lệch minh họa lượt quét vào mở rộng không gian ở câu 3 và nhồi câu kết bốn tầng vế.
- **Khoa học 1** [W=v7, X=v8_2, Y=v4, Z=v6] (v4=10 (433) · v6=9 (333) · v7=9 (333) · v8_2=10 (433)): X và Y giữ đủ mọi con số, đơn vị, phạm vi không gian, mốc trình tự sau đợt sơn lại mặt tiền vàng nhạt và giới hạn đối chiếu, riêng Y tính đúng tỷ lệ gần 22%; W và Z phân tích chặt chẽ, riêng Z tính đúng bình quân 8,4 lần và gần 22%, nhưng cả hai đều bỏ mốc trình tự sau đợt sơn lại trước khi nêu nhận định nhân quả, còn W lược thêm chi tiết vàng nhạt.
- **Khoa học 2** [W=v8_2, X=v6, Y=v7, Z=v4] (v4=10 (433) · v6=9 (333) · v7=9 (333) · v8_2=10 (433)): W và Z giữ trọn mọi số liệu, đơn vị, phạm vi và mốc "sau đợt sơn lại mặt tiền vàng nhạt" trước khi bác bỏ quy kết nhân quả (W nổi bật ở S1 chặt về "tăng hay giảm", Z tính đúng gần 22% tổng lượt); X tính đúng 8,4 lần/người và gần 22% nhưng lược mốc trình tự "sau đợt sơn lại" khi nêu số liệu 2024; Y cũng lược cả mốc "sau đợt sơn lại" lẫn chi tiết "vàng nhạt" dù chứng minh tốt độ lệch lượt quét.

### Bài I · ASEAN ngữ cảnh W32–W34 (2 câu)

**v4.0.1**

> Trong tiến trình đó, các sáng kiến ưu tiên kinh tế do Việt Nam thúc đẩy thực hiện trong vai trò Chủ tịch ASEAN năm 2020 có thể tiếp tục góp phần vào sự phát triển chung của ASEAN trong các giai đoạn tiếp theo. Thông qua việc phối hợp với các nước thành viên rà soát việc triển khai Kế hoạch Tổng thể AEC 2025 và hoàn thiện Kế hoạch Chiến lược AEC giai đoạn 2026 - 2030, Việt Nam đã cho thấy sự chuyển biến về năng lực tham gia xây dựng các định hướng hợp tác dài hạn của ASEAN.

**v6.0.0**

> Những chuyển biến này cho thấy các sáng kiến ưu tiên kinh tế được Việt Nam thúc đẩy thực hiện trong vai trò Chủ tịch ASEAN năm 2020 có thể tiếp tục góp phần vào sự phát triển chung của ASEAN trong các giai đoạn tiếp theo. Trong quá trình phối hợp với các nước thành viên rà soát kết quả thực hiện kế hoạch tổng thể và hoàn thiện chiến lược cho giai đoạn mới, Việt Nam đã thể hiện bước chuyển về năng lực tham gia thúc đẩy các ưu tiên và xây dựng những định hướng hợp tác kinh tế dài hạn của ASEAN.

**v7.0.0**

> Những chuyển biến này cho thấy các sáng kiến ưu tiên kinh tế do Việt Nam thúc đẩy thực hiện trong vai trò Chủ tịch ASEAN năm 2020 có thể tiếp tục góp phần vào sự phát triển chung của ASEAN trong các giai đoạn tiếp theo. Trong quá trình phối hợp với các nước thành viên rà soát kết quả thực hiện kế hoạch tổng thể và hoàn thiện Kế hoạch Chiến lược AEC giai đoạn 2026 - 2030, Việt Nam đã thể hiện bước chuyển về năng lực tham gia xây dựng các định hướng hợp tác dài hạn của khu vực.

**v8.2.0**

> Tiến trình này cho thấy các sáng kiến ưu tiên kinh tế mà Việt Nam thúc đẩy thực hiện trong nhiệm kỳ Chủ tịch ASEAN năm 2020 có thể góp phần vào sự phát triển chung của Hiệp hội trong các giai đoạn tiếp theo. Thông qua việc cùng các nước thành viên rà soát kết quả triển khai và hoàn thiện kế hoạch chiến lược mới, Việt Nam đã thể hiện sự chuyển biến về năng lực tham gia xây dựng các định hướng hợp tác kinh tế dài hạn của ASEAN.

**Nhận xét ẩn danh (đã giải mã nhãn):**
- **Văn phong 1** [W=v7, X=v4, Y=v8_2, Z=v6] (v4=6 (222) · v6=7 (223) · v7=8 (323) · v8_2=9 (333)): Y liền mạch và súc tích nhất nhờ liên kết "Tiến trình này cho thấy", luân phiên "Hiệp hội/ASEAN" tránh lặp từ và khái quát gọn "kế hoạch chiến lược mới", chỉ hơi nhẹ ở "mà Việt Nam thúc đẩy thực hiện"; W giọng êm, chốt "của khu vực" thoáng nhưng câu 2 bê nguyên tên dài "Kế hoạch Chiến lược AEC giai đoạn 2026 - 2030" từ đoạn trước và lặp "ASEAN", "thực hiện"; Z khái quát tên kế hoạch tốt nhưng lặp "ASEAN" ba lần cùng "thúc đẩy", "ưu tiên", "thực hiện" và câu 2 hơi dài; X lặp nặng "việc... việc", "Kế hoạch", "AEC", "ASEAN" và dùng "Việt Nam đã cho thấy" kém chặt.
- **Văn phong 2** [W=v4, X=v8_2, Y=v6, Z=v7] (v4=6 (222) · v6=6 (222) · v7=7 (322) · v8_2=10 (433)): X mượt và chuẩn giọng quan hệ quốc tế nhất, liên kết gọn với ba đoạn trên qua "Tiến trình này", linh hoạt "Hiệp hội/ASEAN" và khái quát "kế hoạch chiến lược mới" không kể lặp tên văn kiện; Z giữ giọng gọn và khép tự nhiên bằng "của khu vực" nhưng mở đầu "Những chuyển biến này" hơi lỏng mạch và ghép lệch "kế hoạch tổng thể" với tên đầy đủ "Kế hoạch Chiến lược AEC giai đoạn 2026 - 2030"; W liên kết "Trong tiến trình đó" ổn nhưng gượng cụm "Việt Nam đã cho thấy", lặp "việc... việc...", lặp ba lần "ASEAN" và chép đủ tên hai kế hoạch; Y lặp dày đặc "ASEAN", "thúc đẩy", "thực hiện", "ưu tiên", "giai đoạn" cùng bị động "được Việt Nam thúc đẩy thực hiện" và câu 2 thừa chữ.
- **Khoa học 1** [W=v4, X=v7, Y=v8_2, Z=v6] (v4=8 (323) · v6=9 (423) · v7=8 (323) · v8_2=10 (433)): Y chuẩn mực khi giữ đúng mức chắc chắn có thể góp phần, khóa phạm vi hợp tác kinh tế dài hạn của ASEAN và lược chi tiết đã có ở đoạn trước; Z giữ đúng phạm vi kinh tế và cụm trong quá trình hoàn thiện nhưng chèn từ tiếp tục vào có thể tiếp tục góp phần gây tiền giả định đóng góp trước đó; W và X cùng chèn tiếp tục và mở rộng phạm vi khỏi lĩnh vực kinh tế, trong đó W bỏ từ quá trình trước hoàn thiện còn X nới ASEAN thành khu vực.
- **Khoa học 2** [W=v4, X=v8_2, Y=v6, Z=v7] (v4=9 (423) · v6=9 (423) · v7=8 (323) · v8_2=10 (433)): X duy nhất giữ nguyên mức chắc chắn "có thể góp phần" (không thêm "tiếp tục"), khóa chặt phạm vi "hợp tác kinh tế dài hạn của ASEAN" và lược gọn tên kế hoạch đúng chuẩn tiểu kết; W và Y đều đẩy nhẹ mức chắc chắn với "có thể tiếp tục góp phần" dù năm 2020 còn 6/13 sáng kiến chưa hoàn thành (Y còn dùng "Những chuyển biến này" hơi lỏng); Z vừa thêm "tiếp tục" vừa mở rộng phạm vi S2 sang "hợp tác dài hạn của khu vực" làm mờ yếu tố kinh tế và ASEAN.

### Bài J · Nhà xuất bản 1986–1990 (2 câu)

**v4.0.1**

> Trong phạm vi hoạt động của nhà xuất bản, nếu giai đoạn 1986–1989 ban biên tập lựa chọn các bản dịch đã hoàn thành để xuất bản, thì từ năm 1990 ban còn đặt dịch một số công trình theo đề xuất của các khoa. Thông qua hoạt động đặt dịch trên cơ sở đề xuất đó, ban biên tập đã mở rộng vai trò sang khâu chuẩn bị nguồn bản thảo, mặc dù hội đồng vẫn duyệt danh mục cuối cùng.

**v6.0.0**

> Bên cạnh việc chọn các bản dịch đã hoàn thành để xuất bản như giai đoạn 1986–1989, từ năm 1990, ban biên tập của nhà xuất bản này còn đặt dịch một số công trình theo đề xuất của các khoa. Chuyển biến này cho thấy trong phạm vi hoạt động của nhà xuất bản, ban biên tập không chỉ đảm nhiệm khâu lựa chọn bản dịch sẵn có mà còn mở rộng vai trò sang tham gia chuẩn bị một phần nguồn bản thảo, mặc dù thẩm quyền duyệt danh mục cuối cùng vẫn thuộc về hội đồng.

**v7.0.0**

> Như vậy, tại nhà xuất bản này, bên cạnh việc chọn các bản dịch đã hoàn thành để xuất bản như giai đoạn 1986–1989, từ năm 1990 ban biên tập còn đặt dịch một số công trình theo đề xuất của các khoa. Chuyển biến này cho thấy ban biên tập không chỉ dừng ở khâu tuyển chọn bản thảo có sẵn mà còn tham gia sớm hơn vào việc chuẩn bị nguồn bản dịch của nhà xuất bản, mặc dù hội đồng vẫn duyệt danh mục cuối cùng.

**v8.2.0**

> Hoạt động của nhà xuất bản này có chuyển biến từ năm 1990: trong giai đoạn 1986–1989, ban biên tập chọn các bản dịch đã hoàn thành để xuất bản, còn từ mốc đó ban đặt dịch thêm một số công trình theo đề xuất của các khoa. Mặc dù hội đồng vẫn duyệt danh mục cuối cùng, ban biên tập không chỉ dừng ở vai trò lựa chọn bản thảo có sẵn mà đã tham gia sớm hơn vào quá trình tạo nguồn bản dịch của nhà xuất bản.

**Nhận xét ẩn danh (đã giải mã nhãn):**
- **Văn phong 1** [W=v4, X=v7, Y=v8_2, Z=v6] (v4=8 (332) · v6=8 (323) · v7=8 (323) · v8_2=10 (433)): Y toàn diện nhất nhờ mở đầu chốt chuyển biến rõ trước dấu hai chấm, dùng từ tự nhiên ("từ mốc đó", "quá trình tạo nguồn bản dịch") và đưa mệnh đề nhượng bộ "Mặc dù hội đồng..." lên đầu để dồn trọng tâm cuối câu sắc nét; W gọn nhất nhưng câu 2 nối hơi thừa chữ ("Thông qua hoạt động đặt dịch trên cơ sở đề xuất đó") và lực đối sánh nhẹ hơn; X có câu 2 khái quát sắc ("không chỉ dừng ở khâu tuyển chọn...") nhưng câu 1 xếp chồng bốn trạng ngữ mở đầu ("Như vậy, tại nhà xuất bản này, bên cạnh việc..., từ năm 1990"); Z mượt ở câu 1 nhưng câu 2 hơi rườm với "trong phạm vi hoạt động của nhà xuất bản" và chuỗi "mở rộng vai trò sang tham gia chuẩn bị".
- **Văn phong 2** [W=v7, X=v4, Y=v8_2, Z=v6] (v4=8 (332) · v6=6 (222) · v7=7 (322) · v8_2=9 (333)): Y chặt chẽ nhất nhờ câu 1 tách hai chấm gọn mạch và câu 2 đưa "Mặc dù..." lên đầu để khép dứt khoát vào vai trò ban biên tập, chỉ hơi gợn sắc thái hành chính nhẹ ở "tạo nguồn"; X rất súc tích với cặp "nếu... thì..." và cụm "mở rộng vai trò sang khâu chuẩn bị nguồn bản thảo", nhưng chuyển ý "trên cơ sở đề xuất đó" hơi nặng và khép hơi mềm bằng vế "mặc dù"; W khái quát câu 2 tốt ("tham gia sớm hơn vào việc chuẩn bị nguồn bản dịch") song câu 1 xếp chồng nhiều trạng ngữ đầu câu; Z vướng chuỗi động từ cồng kềnh "mở rộng vai trò sang tham gia chuẩn bị một phần nguồn bản thảo" và câu 2 dài hơn các bản khác.
- **Khoa học 1** [W=v6, X=v7, Y=v8_2, Z=v4] (v4=9 (423) · v6=10 (433) · v7=9 (333) · v8_2=9 (333)): W giữ trọn mốc, thẩm quyền duyệt của hội đồng, phạm vi một nhà xuất bản và diễn đạt chặt nhất với cụm bản dịch sẵn có cùng tham gia chuẩn bị một phần nguồn bản thảo; X và Y đúng phạm vi và vai trò nhưng ở câu 2 nới cụm bản dịch đã hoàn thành thành bản thảo có sẵn; Z giữ đúng dữ kiện câu 1 nhưng ở câu 2 nói mở rộng vai trò sang khâu chuẩn bị nguồn bản thảo mà thiếu sắc thái tham gia và một phần.
- **Khoa học 2** [W=v4, X=v6, Y=v7, Z=v8_2] (v4=9 (423) · v6=10 (433) · v7=9 (333) · v8_2=9 (333)): X chuẩn xác tuyệt đối khi giữ đúng "bản dịch sẵn có", giới hạn "tham gia chuẩn bị một phần nguồn bản thảo", khóa hai lần phạm vi một nhà xuất bản và nêu rõ thẩm quyền duyệt của hội đồng; W giữ "trên cơ sở đề xuất đó" nhưng S2 viết "mở rộng vai trò sang khâu chuẩn bị nguồn bản thảo" thiếu từ định lượng "tham gia/một phần" làm hơi rộng phạm vi vai trò; Y và Z bám sát giới hạn nhưng S2 gọi "các bản dịch đã hoàn thành" thành "bản thảo có sẵn" hơi rộng hơn tư liệu.

## 5. Giới hạn phép thử
- Cả 4 phiên bản được viết và chấm trên cùng họ mô hình trong các phiên cách ly; mỗi phiên bản chạy 1 lượt/đề.
- Vòng 2 và vòng 3 tinh chỉnh `SKILL.md` dựa trên phân tích lỗi của vòng trước trên tập 10 đề này (gồm 4 đề mới hoàn toàn E–H chưa từng xuất hiện ở v1–v7); cần tiếp tục kiểm chứng thêm trên bài luận thực tế mới của người dùng.
- Điểm khoa học đo độ trung thực với tư liệu trong đề, không thay thế kiểm chứng sử liệu độc lập ngoài đời thực.
