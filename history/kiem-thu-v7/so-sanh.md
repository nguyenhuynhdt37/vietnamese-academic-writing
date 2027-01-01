# Kiểm thử ẩn danh văn phong học thuật tiếng Việt

Ba phiên bản v4.0.1, v6.0.0 và v7.0.0 cùng làm 12 bài, mỗi phiên bản viết một lần mỗi bài. Sáu phiên viết tách [đề A–F](mot.txt) khỏi [đề G–L](hai.txt). Cả 12 đề là tình huống mới do AgY soạn. Các phiên AgY viết và chấm chạy tách biệt với cùng mô hình Gemini Carbon Medium. Bài viết dùng nội dung hướng dẫn và mẫu câu trích từ từng phiên bản trong đầu vào, không tra cứu bên ngoài.

Mỗi thang có hai phiên chấm độc lập của cùng họ mô hình, với thứ tự X, Y, Z thay đổi theo bài và giám khảo. Mỗi bản xuất hiện bốn lần ở mỗi vị trí trong mỗi phiếu. Mọi điểm đều là điểm do mô hình chấm. Điểm một bài là trung bình hai phiếu. Trung bình toàn bộ tính trực tiếp từ 24 điểm của mỗi phiên bản cho mỗi thang. Không gộp hai thang. Chênh lệch nhỏ chưa chứng minh ưu thế ổn định.

Văn phong đối chiếu với đoạn chỉnh sửa chuẩn và tám câu trích từ Word của lần v6. Chất lượng khoa học chỉ đo độ trung thành và lập luận theo dữ liệu đề, không xác minh độc lập sự kiện lịch sử. [Điểm thành phần](diem.csv) · [Khóa nhãn](keys.json)

## Độ giống văn phong chuẩn

Chấm nghiêm từng nhãn độc lập. Áp dụng thang này.

| Bài | v4 | v6 | v7 |
|---|---:|---:|---:|
| A · Rác thải biển ASEAN | 7.500 | 7.000 | 5.500 |
| B · Tín chỉ ASEAN | 7.500 | 5.500 | 8.000 |
| C · Theo dõi huyết áp | 7.000 | 6.500 | 6.000 |
| D · Hòa giải trực tuyến | 8.500 | 7.000 | 7.000 |
| E · Đối chiếu bản dịch | 7.000 | 7.500 | 7.500 |
| F · Di chỉ lò gốm | 7.000 | 6.500 | 7.000 |
| G · Hỗ trợ học nghề | 6.000 | 7.000 | 6.000 |
| H · Đọc hiểu song ngữ | 8.500 | 7.000 | 7.000 |
| I · Vận hành cống | 5.500 | 5.500 | 7.000 |
| J · Phố đi bộ | 6.500 | 7.500 | 5.500 |
| K · Tư liệu đào kênh | 7.000 | 7.000 | 7.500 |
| L · Truyền dạy hát nghi lễ | 7.500 | 6.000 | 6.000 |
| ASEAN | 7.500 | 6.250 | 6.750 |
| Ngoài ASEAN | 7.050 | 6.750 | 6.650 |
| **Cả 12 bài** | 7.125 | 6.667 | 6.667 |

Hai lượt trùng tổng điểm ở 15/36 đoạn, lệch trung bình 0.750 điểm, nhiều nhất 3 điểm.

[Phiếu 1](style1/scores.txt) · [Đề ẩn danh](style1/test.md) · v4 7.500 · v6 7.167 · v7 6.833

[Phiếu 2](style2/scores.txt) · [Đề ẩn danh](style2/test.md) · v4 6.750 · v6 6.167 · v7 6.500

So với v4, v7 cao hơn ở 4 bài, bằng điểm ở 2 bài, thấp hơn ở 6 bài.

So với v6, v7 cao hơn ở 4 bài, bằng điểm ở 4 bài, thấp hơn ở 4 bài.

## Chất lượng khoa học

Chấm nghiêm từng nhãn độc lập. Áp dụng thang này.

| Bài | v4 | v6 | v7 |
|---|---:|---:|---:|
| A · Rác thải biển ASEAN | 8.000 | 9.500 | 7.000 |
| B · Tín chỉ ASEAN | 7.500 | 9.000 | 9.500 |
| C · Theo dõi huyết áp | 9.000 | 9.500 | 9.000 |
| D · Hòa giải trực tuyến | 7.500 | 9.000 | 9.500 |
| E · Đối chiếu bản dịch | 8.000 | 10.000 | 9.500 |
| F · Di chỉ lò gốm | 8.500 | 9.500 | 10.000 |
| G · Hỗ trợ học nghề | 6.500 | 8.000 | 7.500 |
| H · Đọc hiểu song ngữ | 9.500 | 10.000 | 9.000 |
| I · Vận hành cống | 9.000 | 8.500 | 8.000 |
| J · Phố đi bộ | 10.000 | 8.000 | 9.000 |
| K · Tư liệu đào kênh | 10.000 | 8.500 | 9.000 |
| L · Truyền dạy hát nghi lễ | 9.000 | 10.000 | 9.000 |
| ASEAN | 7.750 | 9.250 | 8.250 |
| Ngoài ASEAN | 8.700 | 9.100 | 8.950 |
| **Cả 12 bài** | 8.542 | 9.125 | 8.833 |

Hai lượt trùng tổng điểm ở 22/36 đoạn, lệch trung bình 0.389 điểm, nhiều nhất 1 điểm.

[Phiếu 1](science1/scores.txt) · [Đề ẩn danh](science1/test.md) · v4 8.333 · v6 9.000 · v7 8.750

[Phiếu 2](science2/scores.txt) · [Đề ẩn danh](science2/test.md) · v4 8.750 · v6 9.250 · v7 8.917

So với v4, v7 cao hơn ở 5 bài, bằng điểm ở 2 bài, thấp hơn ở 5 bài.

So với v6, v7 cao hơn ở 5 bài, bằng điểm ở 0 bài, thấp hơn ở 7 bài.

## A · Rác thải biển ASEAN

**v4**

> Trong khuôn khổ Khung Hành động khu vực về rác thải nhựa biển được ASEAN thông qua năm 2021 nhằm hỗ trợ chia sẻ quy trình giám sát, nhóm công tác kỹ thuật Việt Nam giai đoạn 2022–2023 đã khảo sát 12 tỉnh ven biển và đề xuất bộ tiêu chí phân loại rác tại cảng cá để Ban Thư ký ASEAN tiếp nhận làm tài liệu tham khảo chung thay vì ban hành quy chuẩn bắt buộc. Hoạt động này bổ sung dữ liệu thực địa từ phía Việt Nam cho cơ chế tham khảo khu vực, song mức tăng 18% lượng rác thu gom vào cuối năm 2023 chỉ tính trên 5 cảng cá có trạm cân và chưa tách yếu tố mùa vụ đánh bắt nên chưa đủ cơ sở xác lập tác động trực tiếp của bộ tiêu chí trên.

**v6**

> Trong khuôn khổ Khung Hành động khu vực về rác thải nhựa biển được ASEAN thông qua năm 2021 nhằm hỗ trợ các nước chia sẻ quy trình giám sát, nhóm công tác kỹ thuật Việt Nam giai đoạn 2022–2023 đã khảo sát 12 tỉnh ven biển và đề xuất bộ tiêu chí phân loại rác tại cảng cá, song tài liệu này chỉ được Ban Thư ký ASEAN tiếp nhận để tham khảo chung mà không ban hành thành quy chuẩn bắt buộc. Mặc dù báo cáo cuối năm 2023 ghi nhận lượng rác thu gom tăng 18%, mức tăng này chỉ tính trên 5 cảng cá có trạm cân và chưa tách tác động mùa vụ đánh bắt nên chưa đủ cơ sở khẳng định hiệu quả trực tiếp của bộ tiêu chí đề xuất.

**v7**

> Trong khuôn khổ Khung Hành động khu vực về rác thải nhựa biển năm 2021, nhóm công tác kỹ thuật Việt Nam giai đoạn 2022–2023 đã tham gia hỗ trợ chia sẻ quy trình giám sát khi khảo sát 12 tỉnh ven biển và đề xuất bộ tiêu chí phân loại rác tại cảng cá, song Ban Thư ký ASEAN chỉ tiếp nhận tài liệu này để tham khảo chung chứ không ban hành quy chuẩn bắt buộc. Đối với kết quả thực thi, mức tăng 18% lượng rác thu gom theo báo cáo cuối năm 2023 mới tính trên 5 cảng cá có trạm cân và chưa tách tác động của mùa vụ đánh bắt, nên chưa đủ căn cứ quy kết biến động này cho bộ tiêu chí đã đề xuất.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 8 · v6 8 · v7 6

v4 trừ từ vựng ở 'để Ban Thư ký ASEAN tiếp nhận' làm lệch quan hệ kết quả sang mục đích và câu đầu lồng nhiều tầng định ngữ; v6 câu đầu nặng vế 'Trong khuôn khổ... được ASEAN thông qua... nhằm hỗ trợ...' và hai câu còn pha nét kể lại tuần tự theo tư liệu; v7 ghép gượng 'tham gia hỗ trợ chia sẻ quy trình giám sát khi khảo sát', mở câu bằng cụm hành chính 'Đối với kết quả thực thi', câu dài và khái quát còn mỏng.

**Phiếu 2** · v4 7 · v6 6 · v7 5

v6 bê nguyên cụm dài từ đề như “nhằm hỗ trợ các nước chia sẻ quy trình giám sát”, câu 1 lồng nhiều vế phụ thuộc và chủ yếu kể lại tuần tự ba dữ kiện trước khi gắn ý rào đón ở cuối; v7 ghép lệch quan hệ nghĩa ở “tham gia hỗ trợ chia sẻ quy trình giám sát khi khảo sát”, mở câu bằng khuôn hành chính “Đối với kết quả thực thi”, dùng từ “quy kết biến động” nặng sắc thái tiêu cực và chỉ thuật nối đuôi tư liệu; v4 gợn nhẹ sắc thái mục đích ở “đề xuất... để Ban Thư ký ASEAN tiếp nhận làm tài liệu tham khảo chung thay vì”, câu 1 còn dài nhiều vế, có bước khái quát “bổ sung dữ liệu thực địa từ phía Việt Nam cho cơ chế tham khảo khu vực” nhưng nửa sau câu 2 vẫn liệt kê lại chi tiết như đề.

### Chất lượng khoa học

**Phiếu 1** · v4 8 · v6 9 · v7 7

v7 bị trừ thành phần 1 do cụm "Khung Hành động khu vực về rác thải nhựa biển năm 2021" làm mờ chủ thể "ASEAN thông qua" và cụm "đã tham gia hỗ trợ chia sẻ quy trình giám sát" gắn nhầm mục đích của Khung sang hành động của nhóm công tác Việt Nam, trừ thành phần 2 do tự gán liên kết "Trong khuôn khổ..." và gọi mức tăng 18% là "Đối với kết quả thực thi"; v4 bị trừ thành phần 1 do thiếu đối tượng "các nước" ở cụm "nhằm hỗ trợ chia sẻ quy trình giám sát", trừ thành phần 2 do tự gán quan hệ "Trong khuôn khổ...", gán mục đích bằng từ "để Ban Thư ký ASEAN tiếp nhận" và suy diễn thêm "bổ sung dữ liệu thực địa từ phía Việt Nam cho cơ chế tham khảo khu vực"; v6 bị trừ thành phần 2 do cụm "Trong khuôn khổ Khung Hành động khu vực..." tự đặt khảo sát của Việt Nam vào khuôn khổ Khung 2021 khi tư liệu chưa xác nhận.

**Phiếu 2** · v4 8 · v6 10 · v7 7

v4 trừ mục 1 do lược nguồn báo cáo ở cụm vào cuối năm 2023 và trừ mục 2 do tự gán mục đích ở cụm để Ban Thư ký ASEAN tiếp nhận làm tài liệu tham khảo chung cùng suy luận ngoài nguồn bổ sung dữ liệu thực địa từ phía Việt Nam cho cơ chế tham khảo khu vực; v6 đạt tối đa; v7 trừ mục 1 do lược chủ thể ASEAN thông qua và gán nhầm vai trò ở cụm nhóm công tác kỹ thuật Việt Nam giai đoạn 2022–2023 đã tham gia hỗ trợ chia sẻ quy trình giám sát, trừ mục 2 do cụm Đối với kết quả thực thi ngầm giả định bộ tiêu chí đã được áp dụng.

## B · Tín chỉ ASEAN

**v4**

> Sau khi mạng lưới trao đổi tín chỉ ASEAN có sáu trường đại học Việt Nam tham gia từ năm 2018 được đánh giá là “bước đầu tạo kênh đối chiếu môn học giữa các khoa tham gia”[6], năm 2024 một chương trình mang tên gọi tương tự tiếp tục triển khai tại hai trường trong nhóm trên nhưng hồ sơ chưa xác nhận việc sử dụng lại bộ tiêu chí năm 2018. Vì vậy, tư liệu hiện có chưa đủ căn cứ khẳng định quan hệ kế thừa giữa hai chương trình, đồng thời vai trò của các trường ở cả hai giai đoạn vẫn giới hạn ở việc hội đồng trường đề xuất danh mục học phần tương đương trong khi quyền công nhận văn bằng thuộc cơ quan quản lý cấp bộ.

**v6**

> Sau khi sáu trường đại học Việt Nam tham gia mạng lưới trao đổi tín chỉ ASEAN từ năm 2018 với cơ chế được báo cáo năm 2020 nhận định là “bước đầu tạo kênh đối chiếu môn học giữa các khoa tham gia”[6], đến năm 2024 chỉ có hai trường trong nhóm trên triển khai chương trình mang tên gọi tương tự và hồ sơ không xác nhận việc dùng lại bộ tiêu chí năm 2018. Vì vậy, chưa đủ căn cứ xác lập sự kế thừa đối với cơ chế trước đó, đồng thời ở cả hai giai đoạn hội đồng trường chỉ đề xuất danh mục học phần tương đương còn quyền công nhận văn bằng vẫn thuộc cơ quan quản lý cấp bộ.

**v7**

> Mặc dù mạng lưới trao đổi tín chỉ ASEAN có sáu trường đại học Việt Nam tham gia từ năm 2018 được báo cáo năm 2020 nhận định là “bước đầu tạo kênh đối chiếu môn học giữa các khoa tham gia”[6], chương trình mang tên gọi tương tự năm 2024 tại hai trường trong nhóm này vẫn chưa đủ căn cứ coi là sự kế thừa cơ chế cũ do hồ sơ không xác nhận việc dùng lại bộ tiêu chí năm 2018. Xuyên suốt cả hai giai đoạn, phạm vi tham gia của các cơ sở đào tạo chỉ dừng ở việc hội đồng trường đề xuất danh mục học phần tương đương, còn quyền công nhận văn bằng vẫn thuộc cơ quan quản lý cấp bộ.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 8 · v6 6 · v7 9

v4 câu đầu nặng cụm lồng 'Sau khi mạng lưới... có sáu trường... được đánh giá là' và thiên về thuật lại trước khi dồn hai nhận định vào câu sau bằng 'đồng thời... trong khi'; v7 chỉ trừ nhịp câu do câu đầu lồng nhiều tầng phụ thuộc từ 'Mặc dù mạng lưới...' đến 'do hồ sơ không xác nhận'; v6 thiếu chủ ngữ ở 'Vì vậy, chưa đủ căn cứ xác lập sự kế thừa', câu đầu kể tuyến tính 'Sau khi... đến năm 2024 chỉ có' và nối ý dàn trải 'đồng thời... còn'.

**Phiếu 2** · v4 7 · v6 5 · v7 7

v7 dùng “Xuyên suốt cả hai giai đoạn” hơi thiên sắc thái hùng biện, câu 1 lồng định ngữ nhiều tầng ở “mạng lưới trao đổi tín chỉ ASEAN có sáu trường đại học Việt Nam tham gia từ năm 2018 được báo cáo năm 2020 nhận định là” và hai câu đứng như hai ý đính chính song song thiếu khái quát chung; v6 gượng ở cụm “với cơ chế được báo cáo năm 2020 nhận định là”, câu 2 khuyết chủ ngữ sau “Vì vậy, chưa đủ căn cứ” rồi ghép cơ học vế thẩm quyền bằng “đồng thời” làm mờ trục câu và chủ yếu kể nối dữ kiện; v4 dùng “tiếp tục triển khai” ngầm gợi tính nối tiếp mâu thuẫn nhẹ với nhận định chưa đủ căn cứ kế thừa, lược mất chủ thể báo cáo thành bị động “được đánh giá là”, câu 1 lồng định ngữ dài và câu 2 vẫn ghép hai kết luận rời bằng “đồng thời”.

### Chất lượng khoa học

**Phiếu 1** · v4 7 · v6 9 · v7 9

v4 bị trừ thành phần 1 do cụm bị động "được đánh giá là" làm mờ chủ thể và mốc thời gian "báo cáo năm 2020 nhận định" của trích dẫn [6], trừ thành phần 2 do cụm "tiếp tục triển khai" ngầm định tính nối tiếp và đổi "hồ sơ không xác nhận" thành "hồ sơ chưa xác nhận"; v7 bị trừ thành phần 1 do cụm "phạm vi tham gia của các cơ sở đào tạo chỉ dừng ở việc hội đồng trường đề xuất" mở rộng giới hạn của riêng "hội đồng trường" sang toàn bộ phạm vi tham gia của cơ sở đào tạo; v6 bị trừ thành phần 1 do cụm "chỉ có hai trường trong nhóm trên triển khai" đổi thế bị động "được triển khai tại hai trường" thành chủ động và thêm từ giới hạn "chỉ có" chưa nêu trực tiếp trong tư liệu.

**Phiếu 2** · v4 8 · v6 9 · v7 10

v7 đạt tối đa; v6 trừ mục 1 do tự thêm từ hạn định ở cụm chỉ có hai trường trong nhóm trên triển khai trong khi tư liệu không nêu tính loại trừ; v4 trừ mục 1 do lược chủ thể báo cáo năm 2020 ở cụm được đánh giá là và đổi không xác nhận thành chưa xác nhận, trừ mục 2 do cụm tiếp tục triển khai ngầm hàm ý kế thừa trước khi phủ định đủ căn cứ.

## C · Theo dõi huyết áp

**v4**

> Sau sáu tháng trạm y tế huyện triển khai tin nhắn nhắc uống thuốc đối với 450 người tăng huyết áp được phát hiện năm 2023, tỷ lệ kiểm soát huyết áp đạt 64% tính riêng trên 180 người tái khám đủ ba lần, trong khi báo cáo giám sát ghi nhận “mức độ tuân thủ lịch tái khám còn chênh lệch rõ giữa các thôn xa trạm”[4]. Mặc dù số ca nhập viện do biến chứng tim mạch trong huyện giảm nhẹ cùng thời kỳ, việc địa phương đồng thời thực hiện chiến dịch giảm muối và chưa có nhóm đối chứng khiến biến chuyển này chưa thể quy riêng cho hiệu quả của hệ thống tin nhắn.

**v6**

> Trong chương trình quản lý 450 người tăng huyết áp được phát hiện năm 2023 kèm hệ thống tin nhắn nhắc uống thuốc tại trạm y tế một huyện, tỷ lệ kiểm soát huyết áp 64% sau sáu tháng chỉ tính trên 180 người tái khám đủ ba lần, trong khi báo cáo giám sát nêu rõ “mức độ tuân thủ lịch tái khám còn chênh lệch rõ giữa các thôn xa trạm”[4]. Cùng thời kỳ, số ca nhập viện do biến chứng tim mạch trong huyện tuy giảm nhẹ nhưng diễn ra đồng thời với chiến dịch giảm muối của địa phương và chưa có nhóm đối chứng, nên chưa thể quy kết mức giảm này cho hiệu quả riêng của biện pháp nhắn tin nhắc uống thuốc.

**v7**

> Trong chương trình quản lý tăng huyết áp tại trạm y tế một huyện năm 2023, tỷ lệ kiểm soát huyết áp 64% sau sáu tháng triển khai hệ thống tin nhắn nhắc uống thuốc chỉ tính trên 180 người tái khám đủ ba lần trong tổng số 450 người được phát hiện, nhất là khi báo cáo giám sát nêu rõ “mức độ tuân thủ lịch tái khám còn chênh lệch rõ giữa các thôn xa trạm”[4]. Cùng thời kỳ, mức giảm nhẹ số ca nhập viện do biến chứng tim mạch trong huyện diễn ra đồng thời với chiến dịch giảm muối và chưa có nhóm đối chứng, nên chưa đủ cơ sở tách riêng tác động nhân quả của biện pháp nhắc uống thuốc.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 7 · v6 7 · v7 6

v6 mở đoạn nhồi cụm danh ngữ cộm 'Trong chương trình quản lý 450 người tăng huyết áp được phát hiện năm 2023 kèm hệ thống tin nhắn...' và câu đầu còn nghiêng về kể dữ kiện; v4 dùng 'biến chuyển này' chưa thật chuẩn sắc thái cho mức giảm nhẹ số ca, câu hai nặng danh hóa 'việc địa phương đồng thời thực hiện... khiến' và câu đầu còn pha nét thuật lại; v7 dùng từ nối lệch quan hệ logic ở 'nhất là khi báo cáo giám sát nêu rõ', thừa chữ 'tác động nhân quả' và câu đầu chủ yếu ghép lại chi tiết.

**Phiếu 2** · v4 7 · v6 6 · v7 6

v4 dùng “biến chuyển này” chưa tự nhiên với mức giảm nhẹ ca nhập viện, câu 1 gom thời gian, đối tượng, mẫu số và trích dẫn nối bằng “trong khi” khá nặng vế, mới dừng ở rào đón từng chi tiết chưa khái quát chung chương trình tuyến xã; v7 dùng “nhất là khi” lệch quan hệ nghĩa giữa giới hạn mẫu số 180 người với chênh lệch tuân thủ theo thôn, cụm “tác động nhân quả” thừa chữ, câu 1 nén nhiều cụm giới ngữ và thiên về thuật lại số liệu; v6 ghép từ thô ở “quản lý 450 người... kèm hệ thống tin nhắn”, dùng “quy kết mức giảm này” lệch sắc thái trung tính, cụm mở đầu dài nặng định ngữ bị động và triển khai theo lối kể lại kèm lưu ý cuối câu.

### Chất lượng khoa học

**Phiếu 1** · v4 9 · v6 9 · v7 9

v6 bị trừ thành phần 1 do cụm "chương trình quản lý 450 người tăng huyết áp được phát hiện năm 2023" tự thu hẹp phạm vi chương trình vào đúng 450 người mới phát hiện; v4 bị trừ thành phần 1 do lược từ bất định ở "trạm y tế huyện" và cụm "triển khai tin nhắn nhắc uống thuốc đối với 450 người" tự khẳng định toàn bộ 450 người mới phát hiện đều là đối tượng nhận tin nhắn; v7 bị trừ thành phần 2 do cụm nối "nhất là khi báo cáo giám sát nêu rõ" tự gán quan hệ giải thích trực tiếp giữa chênh lệch tuân thủ ở các thôn xa trạm với việc mẫu thống kê 64% chỉ tính trên 180 người.

**Phiếu 2** · v4 9 · v6 10 · v7 9

v4 trừ mục 1 do viết trạm y tế huyện thay vì trạm y tế một huyện và lược chủ thể phát hiện ở cụm được phát hiện năm 2023; v7 trừ mục 2 do cụm nhất là khi báo cáo giám sát nêu rõ tự gán quan hệ giải thích trực tiếp cho cách tính mẫu số 180 người; v6 đạt tối đa.

## D · Hòa giải trực tuyến

**v4**

> Trong 160 vụ tranh chấp dân sự được tòa án cấp huyện thụ lý năm 2024, tỷ lệ hòa giải thành 55% và thời gian giải quyết trung bình ngắn hơn mức chung của tòa chỉ ghi nhận trong nhóm 40 vụ các bên đồng ý thử nghiệm hòa giải trực tuyến, vốn chủ yếu gồm các tranh chấp có giá trị nhỏ và ít đương sự. Quy trình thử nghiệm này cũng không làm thay đổi thẩm quyền tố tụng khi hòa giải viên chỉ hỗ trợ soạn dự thảo thỏa thuận, còn hiệu lực cưỡng chế chỉ phát sinh khi thẩm phán ra quyết định công nhận.

**v6**

> Số liệu năm 2024 tại một tòa án cấp huyện cho thấy tỷ lệ hòa giải thành 55% chỉ xác định trong phạm vi 40 vụ các bên đồng ý thử nghiệm hòa giải trực tuyến trên tổng số 160 vụ tranh chấp dân sự thụ lý, đồng thời việc thời gian giải quyết trung bình của nhóm trực tuyến ngắn hơn mức chung của tòa cần được đặt trong điều kiện nhóm này chủ yếu gồm các tranh chấp giá trị nhỏ và ít đương sự. Trong quy trình thử nghiệm đó, phân định thẩm quyền tố tụng không thay đổi khi hòa giải viên chỉ hỗ trợ soạn dự thảo thỏa thuận, còn hiệu lực cưỡng chế chỉ phát sinh khi thẩm phán ra quyết định công nhận.

**v7**

> Trong tổng số 160 vụ tranh chấp dân sự do một tòa án cấp huyện thụ lý năm 2024, tỷ lệ hòa giải thành 55% chỉ tính trên 40 vụ có các bên đồng ý thử nghiệm hòa giải trực tuyến, đồng thời thời gian giải quyết trung bình ngắn hơn mức chung của tòa cũng mới ghi nhận ở nhóm vụ việc chủ yếu có giá trị nhỏ và ít đương sự này. Trong quy trình đó, hòa giải viên không được trao quyền công nhận thỏa thuận mà chỉ hỗ trợ soạn dự thảo, còn hiệu lực cưỡng chế chỉ phát sinh khi thẩm phán ra quyết định công nhận.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 9 · v6 8 · v7 7

v6 lặp sát 'chỉ hỗ trợ... chỉ phát sinh' và câu đầu cồng kềnh vì danh hóa 'đồng thời việc thời gian giải quyết trung bình... cần được đặt trong điều kiện'; v7 cụm 'nhóm vụ việc chủ yếu có giá trị nhỏ và ít đương sự này' hơi gượng, lặp 'chỉ... chỉ' và bám hướng đính chính bề mặt 'không được trao quyền công nhận thỏa thuận'; v4 chỉ trừ nhẹ nhịp câu do lặp 'chỉ hỗ trợ... chỉ phát sinh' ở câu kết.

**Phiếu 2** · v4 8 · v6 6 · v7 7

v7 dùng “không được trao quyền công nhận thỏa thuận” mang sắc thái phủ định đối đáp trực tiếp với câu thô, dồn định ngữ dài trước chỉ từ ở “nhóm vụ việc chủ yếu có giá trị nhỏ và ít đương sự này” và trình bày như hai ý sửa lỗi nối tiếp; v4 gợn nhẹ chữ “vốn” mang hơi hướng văn dịch ở “vốn chủ yếu gồm” và câu 1 còn lồng ba tầng thông tin từ tổng thụ lý đến đặc điểm nhóm thử nghiệm, song gom nhóm mẫu và khái quát “không làm thay đổi thẩm quyền tố tụng” sắc nét; v6 diễn đạt cứng kiểu văn dịch ở “cần được đặt trong điều kiện nhóm này”, câu 1 quá dài lạm dụng danh hóa “việc thời gian giải quyết trung bình... ngắn hơn” làm nặng trục câu và dàn trải phần dẫn chứng.

### Chất lượng khoa học

**Phiếu 1** · v4 7 · v6 9 · v7 9

v7 bị trừ thành phần 3 do câu đầu chỉ ghép dữ kiện "tỷ lệ hòa giải thành 55% chỉ tính trên 40 vụ... cũng mới ghi nhận ở nhóm..." mà chưa khái quát trực diện để bác bỏ nhận định giải quyết thành công hơn nửa số vụ dân sự của đoạn thô; v4 bị trừ thành phần 1 do lược "một" ở "được tòa án cấp huyện thụ lý" và viết "tỷ lệ hòa giải thành 55%... chỉ ghi nhận trong nhóm 40 vụ" chưa diễn đạt sát quan hệ mẫu số, trừ thành phần 2 do tự suy thêm nhận định "không làm thay đổi thẩm quyền tố tụng" ngoài dữ liệu đối chiếu của đề, trừ thành phần 3 do chưa làm bật rõ ý bác bỏ mệnh đề hơn nửa số vụ dân sự; v6 bị trừ thành phần 2 do cụm "phân định thẩm quyền tố tụng không thay đổi" tự đưa vào nhận định so sánh trước sau không có trong tư liệu.

**Phiếu 2** · v4 8 · v6 9 · v7 10

v4 trừ mục 1 do viết tòa án cấp huyện làm mờ phạm vi một tòa án cấp huyện và trừ mục 2 do cụm không làm thay đổi thẩm quyền tố tụng suy luận đối sánh trước sau ngoài tư liệu; v6 trừ mục 2 do cụm phân định thẩm quyền tố tụng không thay đổi suy luận vượt dữ kiện; v7 đạt tối đa.

## E · Đối chiếu bản dịch

**v4**

> Đối sánh hai bản dịch tiếng Việt của chuyên luận chính trị tiếng Pháp thế kỷ XVIII cho thấy chương mở đầu bản năm 2008 có nhiều chỗ ngắt đoạn và cụm từ gần giống bản năm 1962 đồng thời đổi cách dịch từ “ý chí toàn dân” sang “ý chí chung”, song chưa có tài liệu xác nhận dịch giả sau đã tham chiếu trực tiếp bản trước. Do cả hai bản dịch đều thiếu cước chú giải thích tiêu chí chọn từ, sự thay đổi thuật ngữ này chưa đủ cơ sở để suy đoán động cơ chuyển ngữ, nhất là khi nghiên cứu tiền nhiệm từng lưu ý “không thể quy mọi biến đổi thuật ngữ về khác biệt lập trường tư tưởng”[9].

**v6**

> Đối chiếu hai bản dịch tiếng Việt của một chuyên luận chính trị tiếng Pháp thế kỷ XVIII cho thấy dù chương mở đầu bản năm 2008 giữ nhiều chỗ ngắt đoạn và cụm từ gần giống bản năm 1962, hiện vẫn chưa có tài liệu xác nhận dịch giả sau đã tham chiếu trực tiếp bản trước. Đồng thời, do cả hai bản đều thiếu cước chú giải thích tiêu chí chọn từ đối với cách dịch “ý chí toàn dân” năm 1962 và “ý chí chung” năm 2008, tư liệu hiện có chưa đủ cơ sở suy đoán nguyên nhân khác biệt thuật ngữ, nhất là khi một nghiên cứu tiền nhiệm từng lưu ý “không thể quy mọi biến đổi thuật ngữ về khác biệt lập trường tư tưởng”[9].

**v7**

> Khi chuyển ngữ một chuyên luận chính trị tiếng Pháp thế kỷ XVIII sang tiếng Việt, cả bản dịch năm 1962 dùng cụm “ý chí toàn dân” lẫn bản dịch năm 2008 đổi thành “ý chí chung” đều thiếu cước chú giải thích tiêu chí chọn từ, đặt ra giới hạn diễn giải như một nghiên cứu tiền nhiệm từng lưu ý rằng “không thể quy mọi biến đổi thuật ngữ về khác biệt lập trường tư tưởng”[9]. Bên cạnh đó, việc chương mở đầu bản năm 2008 giữ nhiều chỗ ngắt đoạn và cụm từ gần giống bản năm 1962 mới phản ánh nét tương đồng cục bộ trên văn bản, chưa đủ căn cứ khẳng định dịch giả sau đã tham chiếu trực tiếp bản trước khi chưa có tài liệu xác nhận.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 7 · v6 8 · v7 8

v7 ghép 'cả bản dịch năm 1962 dùng cụm... lẫn bản dịch năm 2008 đổi thành' hơi cộm, dẫn trích dẫn thừa 'lưu ý rằng' và đuôi câu hai hơi dài ở 'khi chưa có tài liệu xác nhận'; v4 dùng 'động cơ chuyển ngữ' hơi suy diễn sắc thái, câu đầu ghép lệch mạch 'đồng thời đổi cách dịch... song chưa có tài liệu xác nhận dịch giả sau đã tham chiếu' và khái quát chưa tách bạch hai tầng; v6 câu hai lồng nhiều vế 'Đồng thời, do cả hai bản..., tư liệu hiện có..., nhất là khi...' và câu đầu còn sát lối thuật lại.

**Phiếu 2** · v4 7 · v6 7 · v7 7

v4 dùng “suy đoán động cơ chuyển ngữ” thiên sắc thái quy chụp tâm lý, câu 1 ghép cả tương đồng ngắt đoạn lẫn đổi thuật ngữ bằng “đồng thời” trước vế “song chưa có tài liệu xác nhận” làm rối mạch đối lập và làm mờ ranh giới hai trục chứng cứ; v6 thừa sắc thái khẩu ngữ ở “hiện vẫn chưa có”, câu 2 lồng nhiều tầng “Đồng thời, do..., tư liệu..., nhất là khi” và dừng ở hai nhận định song hành chưa nâng thành khái quát chung; v7 bê nguyên cụm mở đầu đề “Khi chuyển ngữ một chuyên luận chính trị tiếng Pháp thế kỷ XVIII sang tiếng Việt”, vế “đặt ra giới hạn diễn giải” nối lỏng chủ ngữ, lặp chữ ở “chưa đủ căn cứ... khi chưa có” và mở đoạn theo lối kể lại đề.

### Chất lượng khoa học

**Phiếu 1** · v4 8 · v6 10 · v7 9

v4 bị trừ thành phần 1 do cấu trúc "chương mở đầu bản năm 2008 có nhiều chỗ... đồng thời đổi cách dịch từ “ý chí toàn dân” sang “ý chí chung”" thu hẹp sai phạm vi đổi thuật ngữ của bản dịch năm 2008 vào riêng chương mở đầu và lược chữ "một" trước "nghiên cứu tiền nhiệm"; v6 giữ đúng toàn bộ dữ kiện, phạm vi, trích dẫn và giới hạn suy luận nên không bị trừ điểm; v7 bị trừ thành phần 2 do cụm "nét tương đồng cục bộ trên văn bản" tự suy luận sự tương đồng chỉ giới hạn cục bộ ở chương mở đầu trong khi tư liệu không có dữ liệu về các chương còn lại.

**Phiếu 2** · v4 8 · v6 10 · v7 10

v6 và v7 đạt tối đa; v4 trừ mục 1 do thu hẹp sai phạm vi khi gắn việc đổi cách dịch từ ý chí toàn dân sang ý chí chung vào riêng chủ ngữ chương mở đầu bản năm 2008 và lược chữ một trước nghiên cứu tiền nhiệm.

## F · Di chỉ lò gốm

**v4**

> Tư liệu khai quật gồm 1.400 mảnh gốm vỡ và 50 hiện vật nguyên dáng cho thấy tỷ lệ men chín đồng đều 72% chỉ tính trên nhóm hiện vật còn nguyên dáng, đồng thời sự xuất hiện của bát men ngọc vẽ hoa văn cúc dây ở cả tầng đất thế kỷ XV và tầng đất thế kỷ XVII vẫn chưa nối được mạch kế thừa liên tục do tầng văn hóa thế kỷ XVI bị xáo trộn. Tương tự, việc kỹ thuật nung chồng đĩa xuất lộ ở tầng thế kỷ XVII sau thời điểm thương nhân nước ngoài được ghi chép cập bến cửa sông mới xác nhận trình tự thời gian chứ chưa cung cấp chứng cứ trực tiếp về quan hệ truyền nghề.

**v6**

> Tư liệu thu được từ hố khai quật gồm 1.400 mảnh gốm vỡ và 50 hiện vật còn nguyên dáng cho thấy tỷ lệ 72% đạt độ chín men đồng đều chỉ tính riêng trên 50 hiện vật nguyên dáng, đồng thời việc bát men ngọc vẽ hoa văn cúc dây tương tự cùng xuất lộ ở tầng đất thế kỷ XV và tầng đất thế kỷ XVII vẫn chưa nối được mạch kế thừa liên tục do tầng văn hóa thế kỷ XVI bị xáo trộn. Bên cạnh đó, dù kỹ thuật nung chồng đĩa xuất hiện ở tầng thế kỷ XVII sau thời điểm thương nhân nước ngoài được ghi chép là cập bến cửa sông, trình tự thời gian này chưa đi kèm chứng cứ trực tiếp cho phép kết luận về việc truyền nghề.

**v7**

> Tại hố khai quật di chỉ lò gốm cổ, tỷ lệ 72% đạt độ chín men đồng đều chỉ tính trên 50 hiện vật còn nguyên dáng bên cạnh 1.400 mảnh gốm vỡ thu được, nên chỉ báo chất lượng này mới có hiệu lực trong phạm vi nhóm hiện vật nguyên dáng. Xét theo diễn biến địa tầng, việc tầng đất thế kỷ XV và tầng đất thế kỷ XVII cùng xuất lộ bát men ngọc vẽ hoa văn cúc dây tương tự vẫn chưa nối được mạch kế thừa liên tục do tầng văn hóa thế kỷ XVI bị xáo trộn, còn kỹ thuật nung chồng đĩa ở tầng thế kỷ XVII dù xuất hiện sau thời điểm thương nhân nước ngoài được ghi chép là cập bến cửa sông nhưng chưa có chứng cứ trực tiếp về việc truyền nghề.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 7 · v6 7 · v7 7

v7 dùng 'mới có hiệu lực' mang sắc thái pháp lý hơn khảo cổ và dồn cả mạch địa tầng lẫn kỹ thuật nung chồng đĩa vào câu hai quá dài nên độ khái quát bị loãng; v6 lặp '50 hiện vật còn nguyên dáng... 50 hiện vật nguyên dáng' và câu đầu ghép ngang hai vấn đề khác trục bằng 'đồng thời' làm pha nét liệt kê; v4 dùng từ chuyển ý 'Tương tự' đầu câu hai chưa khớp quan hệ giữa đứt gãy địa tầng với suy luận nhân quả và câu đầu cũng ghép hai ý khác trục bằng 'đồng thời'.

**Phiếu 2** · v4 7 · v6 6 · v7 7

v6 lặp sát nhau “50 hiện vật còn nguyên dáng” và “50 hiện vật nguyên dáng”, câu 1 quá dài nhồi cả tỷ lệ chín men lẫn địa tầng thế kỷ XV–XVII không cùng trục bằng “đồng thời” và tổng thể ghép tuần tự ba chi tiết tư liệu; v4 dùng từ nối “Tương tự” đầu câu 2 chưa sát quan hệ giữa đứt gãy địa tầng với suy diễn truyền nghề, câu 1 vẫn ôm hai mảng dữ liệu rời bằng “đồng thời” và còn pha nét liệt kê theo thứ tự đề; v7 dùng “chỉ báo chất lượng này mới có hiệu lực” lệch sang giọng thống kê hành chính hiện đại, câu 2 dài trên 60 chữ nối hai vấn đề lớn bằng “còn” và nửa cuối chỉ chép lại nguyên ý đề “chưa có chứng cứ trực tiếp về việc truyền nghề”.

### Chất lượng khoa học

**Phiếu 1** · v4 8 · v6 9 · v7 10

v6 bị trừ thành phần 3 do chỉ nhắc lại "tỷ lệ 72% đạt độ chín men đồng đều chỉ tính riêng trên 50 hiện vật nguyên dáng" mà chưa rút ra ý khái quát về giới hạn đại diện của chỉ báo này trước 1.400 mảnh gốm vỡ; v7 bảo toàn đầy đủ dữ kiện, khoảng trống địa tầng, giới hạn nhân quả và khái quát rõ phạm vi hiệu lực của mẫu hiện vật nguyên dáng nên đạt điểm tối đa; v4 bị trừ thành phần 1 do cụm "bát men ngọc vẽ hoa văn cúc dây" bỏ sót từ "tương tự" trong tư liệu, trừ thành phần 3 do chưa khái quát giới hạn đại diện của mẫu 50 hiện vật nguyên dáng so với 1.400 mảnh vỡ.

**Phiếu 2** · v4 9 · v6 10 · v7 10

v7 đạt tối đa; v4 trừ mục 1 do lược từ tương tự ở cụm bát men ngọc vẽ hoa văn cúc dây khiến mô tả hiện vật giữa hai tầng đất chưa sát tư liệu; v6 đạt tối đa.

## G · Hỗ trợ học nghề

**v4**

> Trong đợt phát 300 phiếu hỗ trợ học nghề ngắn hạn cho lao động nông thôn năm 2024, tỷ lệ 68% có việc làm sau ba tháng chỉ tính trên 120 người trả lời khảo sát điện thoại, còn mức tăng thu nhập bình quân của nhóm phản hồi vào quý IV trùng thời điểm khu công nghiệp lân cận mở rộng tuyển dụng cuối năm nên chưa đủ cơ sở quy kết riêng cho tác động của chính sách. Đối với định hướng năm tới, trung tâm dịch vụ việc làm tỉnh mới dừng ở việc tổng hợp danh sách và kiến nghị tăng mức hỗ trợ, trong khi thẩm quyền quyết định ngân sách thuộc hội đồng nhân dân tỉnh.

**v6**

> Trong chương trình phát 300 phiếu hỗ trợ học nghề ngắn hạn cho lao động nông thôn năm 2024, tỷ lệ 68% có việc làm sau ba tháng chỉ tính trên 120 người trả lời khảo sát điện thoại, còn mức tăng thu nhập bình quân của nhóm phản hồi vào quý IV lại trùng thời điểm khu công nghiệp lân cận mở rộng tuyển dụng cuối năm nên chưa thể quy riêng cho tác động của chính sách. Đối với việc điều chỉnh mức hỗ trợ, trung tâm dịch vụ việc làm tỉnh mới dừng ở khâu tổng hợp danh sách và nêu kiến nghị, trong khi quyền quyết định ngân sách thuộc về hội đồng nhân dân tỉnh.

**v7**

> Trong đợt cấp 300 phiếu hỗ trợ học nghề ngắn hạn cho lao động nông thôn năm 2024, khảo sát điện thoại sau ba tháng ghi nhận tỷ lệ 68% có việc làm nhưng chỉ tính trên 120 người trả lời, còn mức tăng thu nhập bình quân của nhóm phản hồi vào quý IV lại trùng dịp khu công nghiệp lân cận mở rộng tuyển dụng cuối năm. Vì vậy, các số liệu này chưa đủ căn cứ khẳng định chính sách đã tạo việc làm cho phần lớn người nhận phiếu, đồng thời việc tăng mức hỗ trợ mới dừng ở khâu tổng hợp danh sách và kiến nghị của trung tâm dịch vụ việc làm tỉnh trước khi hội đồng nhân dân tỉnh quyết định ngân sách.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 6 · v6 7 · v7 6

v6 mở câu hai bằng 'Đối với việc điều chỉnh mức hỗ trợ' hơi hành chính, dư chữ 'thuộc về' và câu đầu dài còn pha nét kể lại; v4 dùng 'Trong đợt phát' hơi khẩu ngữ, cụm 'Đối với định hướng năm tới' mang giọng báo cáo hành chính bám chữ đoạn thô, câu đầu nhiều vế và lập luận thiên về đính chính tuần tự; v7 dùng 'trùng dịp' hơi khẩu ngữ, câu đầu thuần kể lại số liệu còn câu hai bỏ lửng biến thu nhập và ghép ngang thẩm quyền bằng 'đồng thời'.

**Phiếu 2** · v4 6 · v6 7 · v7 6

v4 dùng “quy kết riêng” lệch sắc thái với tác động chính sách, mở câu 2 bằng khuôn hành chính “Đối với định hướng năm tới”, câu 1 dài ghép mẫu số việc làm với biến nhiễu thu nhập bằng “còn” và chia ý theo lối điểm từng mảnh tư liệu; v7 dùng “trùng dịp” hơi khẩu ngữ, cụm “trước khi hội đồng nhân dân tỉnh quyết định ngân sách” làm lệch quan hệ thẩm quyền thành trình tự mặc định sẽ diễn ra, câu 1 thuần kể lại và câu 2 ghép lỏng hai kết luận bằng “đồng thời”; v6 gợn nhẹ khuôn hành chính “Đối với việc điều chỉnh mức hỗ trợ” và “thuộc về”, câu 1 còn dài khi ôm hai mảng số liệu bằng “còn” và kết đoạn theo kiểu liệt kê thẩm quyền chưa nâng khái quát chung.

### Chất lượng khoa học

**Phiếu 1** · v4 6 · v6 8 · v7 8

v6 bị trừ thành phần 1 do cụm "Trong chương trình phát 300 phiếu" lược mất chủ thể "một tỉnh", trừ thành phần 3 do chưa rút ra nhận định bác bỏ trực diện mệnh đề "đã tạo việc làm cho phần lớn người nhận" của đoạn thô; v4 bị trừ thành phần 1 do cụm "Trong đợt phát 300 phiếu" lược chủ thể "một tỉnh" và cụm "Đối với định hướng năm tới" giữ lại mốc "năm tới" từ đoạn thô không có trong tư liệu gốc, trừ thành phần 2 do mặc nhiên thừa nhận giả định có "định hướng năm tới" ngoài chứng cứ, trừ thành phần 3 do chưa bác bỏ trực diện luận điểm tạo việc làm cho phần lớn người nhận; v7 bị trừ thành phần 1 do cụm "Trong đợt cấp 300 phiếu" lược chủ thể "một tỉnh" và đổi "phát" thành "cấp", trừ thành phần 2 do cụm "trước khi hội đồng nhân dân tỉnh quyết định ngân sách" biến phân định thẩm quyền thành trình tự thời gian hàm ý quyết định sẽ diễn ra.

**Phiếu 2** · v4 7 · v6 8 · v7 7

v4 trừ mục 1 do lược chủ thể một tỉnh và mượn mốc năm tới từ đoạn thô ở cụm Đối với định hướng năm tới dù tư liệu không nêu, trừ mục 3 do chưa bác bỏ nhận định tạo việc làm cho phần lớn người nhận; v7 trừ mục 1 do lược chủ thể một tỉnh, trừ mục 2 do cụm trước khi hội đồng nhân dân tỉnh quyết định ngân sách đẩy nhẹ mức chắc chắn về trình tự phê duyệt, trừ mục 3 do bỏ sót kết luận giới hạn nhân quả của mức tăng thu nhập quý IV; v6 trừ mục 1 do lược chủ thể một tỉnh và trừ mục 3 do chưa khái quát việc mẫu 120 người trả lời không đại diện cho phần lớn trong 300 người nhận phiếu.

## H · Đọc hiểu song ngữ

**v4**

> Sau một học kỳ sử dụng sách bài tập song ngữ tại hai trường tiểu học vùng cao, báo cáo sơ kết ghi nhận “điểm đọc hiểu của học sinh lớp 3 tăng trung bình 1,2 điểm ở hai trường thí điểm”[11], song việc một số câu hỏi suy luận bị rút gọn thành câu hỏi tìm thông tin trực tiếp khi dịch đề kiểm tra từ bản gốc tiếng Việt sang tiếng dân tộc đã làm lệch mức độ yêu cầu giữa hai bản đề. Cùng với sai lệch chuyển ngữ trong công cụ đo lường, việc cả hai trường thí điểm đều được tăng cường giáo viên trợ giảng trực tiếp trên lớp trong học kỳ đó khiến kết quả trên chưa đủ căn cứ để tách riêng tác động của sách bài tập song ngữ.

**v6**

> Sau một học kỳ sử dụng sách bài tập song ngữ tại hai trường tiểu học vùng cao, báo cáo sơ kết ghi nhận “điểm đọc hiểu của học sinh lớp 3 tăng trung bình 1,2 điểm ở hai trường thí điểm”[11], song đối chiếu bản đề kiểm tra cho thấy quá trình dịch từ bản gốc tiếng Việt sang tiếng dân tộc đã rút gọn một số câu hỏi suy luận thành câu hỏi tìm thông tin trực tiếp. Bên cạnh sai lệch chuyển ngữ làm thay đổi yêu cầu của câu hỏi kiểm tra, việc cả hai trường thí điểm đều được tăng cường giáo viên trợ giảng trực tiếp trên lớp trong cùng học kỳ cũng khiến mức tăng điểm nêu trên chưa thể quy riêng cho hiệu quả của sách bài tập song ngữ.

**v7**

> Sau một học kỳ sử dụng sách bài tập song ngữ tại hai trường tiểu học vùng cao, báo cáo sơ kết ghi nhận “điểm đọc hiểu của học sinh lớp 3 tăng trung bình 1,2 điểm ở hai trường thí điểm”[11], song việc đối chiếu đề kiểm tra cho thấy một số câu hỏi suy luận ở bản gốc tiếng Việt đã bị rút gọn thành câu hỏi tìm thông tin trực tiếp khi dịch sang tiếng dân tộc. Bên cạnh sai lệch đo lường phát sinh từ khâu chuyển ngữ đề thi, việc cả hai trường thí điểm cùng được tăng cường giáo viên trợ giảng trực tiếp trên lớp trong học kỳ đó cũng khiến mức tăng điểm nêu trên chưa thể quy riêng cho hiệu quả của tài liệu song ngữ.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 9 · v6 7 · v7 7

v4 chỉ trừ nhịp câu do vế danh hóa dài 'song việc một số câu hỏi suy luận bị rút gọn... khi dịch đề kiểm tra từ bản gốc tiếng Việt sang tiếng dân tộc'; v7 lệch nhẹ thuật ngữ 'khâu chuyển ngữ đề thi' so với đề kiểm tra, câu đầu nặng vế đối chiếu và còn thiên về thuật lại dữ kiện trước khi gom ở câu hai; v6 nhân hóa nhẹ 'quá trình dịch... đã rút gọn', lặp ý giữa cuối câu một với 'sai lệch chuyển ngữ làm thay đổi yêu cầu của câu hỏi kiểm tra' và câu đầu còn nặng kể chi tiết.

**Phiếu 2** · v4 8 · v6 7 · v7 7

v7 dùng “đề thi” thiếu thống nhất với “đề kiểm tra” và chữ hành chính “nêu trên”, câu 1 bê nguyên vế mở đầu đề kéo dài nhiều mệnh đề và toàn bộ câu đầu chỉ thuật lại tư liệu trước khi khái quát ở câu 2; v6 dùng cụm hành chính “mức tăng điểm nêu trên”, cả hai câu đều dài, lặp nguyên khuôn mở đầu đề “Sau một học kỳ sử dụng sách bài tập song ngữ” và mức khái quát hóa còn mỏng; v4 gợn nhẹ việc chép nguyên vế mở đầu đề cùng cụm “kết quả trên”, câu 1 dài 60 chữ lồng danh hóa “việc một số câu hỏi suy luận bị rút gọn... khi dịch... đã làm lệch”, song khái quát sắc nét về độ lệch công cụ đo lường và biến nhiễu.

### Chất lượng khoa học

**Phiếu 1** · v4 9 · v6 10 · v7 9

v7 bị trừ thành phần 1 do đổi "bản đề kiểm tra" thành "đề thi" và "sách bài tập song ngữ" thành "tài liệu song ngữ" chưa thật sát thuật ngữ của tư liệu; v6 giữ chính xác tuyệt đối mọi dữ kiện, trích dẫn [11], sai lệch chuyển ngữ và biến nhiễu giáo viên trợ giảng nên đạt điểm tối đa; v4 bị trừ thành phần 1 do cụm "làm lệch mức độ yêu cầu giữa hai bản đề" gọi tên chưa sát với "bản đề kiểm tra" dịch từ "bản gốc tiếng Việt sang tiếng dân tộc", dễ gây nhầm với hai đề kiểm tra ở hai thời điểm đo.

**Phiếu 2** · v4 10 · v6 10 · v7 9

v6 và v4 đạt tối đa; v7 trừ mục 1 do gọi tên chưa sát tư liệu khi đổi bản đề kiểm tra thành đề thi ở cụm khâu chuyển ngữ đề thi và đổi sách bài tập song ngữ thành tài liệu song ngữ.

## I · Vận hành cống

**v4**

> Sau khi ban quản lý cụm cống thử nghiệm lịch đóng mở theo con nước triều vào tháng 3 năm 2024 và trình phương án để sở nông nghiệp phê duyệt quy trình vận hành liên huyện theo thẩm quyền, độ mặn nội đồng tháng 4 tuy giảm so với tháng 2 nhưng diễn ra đồng thời với lượng mưa thượng nguồn vượt mức trung bình nhiều năm nên chưa thể quy kết riêng cho lịch vận hành mới. Mặt khác, dữ liệu độ mặn năm 2024 được thu từ cảm biến đặt ở tầng nước sâu hơn so với điểm đo thủ công năm 2020, khiến hai tập số liệu khác biệt về điều kiện đo đạc và chưa thể ghép thành chuỗi so sánh đồng nhất.

**v6**

> Phương án đóng mở theo con nước triều do ban quản lý cụm cống thử nghiệm vào tháng 3 năm 2024 mới dừng ở bước trình sở nông nghiệp là cơ quan có thẩm quyền phê duyệt quy trình vận hành liên huyện, trong khi mức giảm độ mặn nội đồng tháng 4 so với tháng 2 lại trùng với lượng mưa thượng nguồn tháng 4 vượt mức trung bình nhiều năm nên chưa đủ căn cứ quy kết cho hiệu quả của lịch vận hành này. Hơn nữa, việc số liệu độ mặn năm 2024 được thu từ cảm biến đặt ở tầng nước sâu hơn so với điểm đo thủ công năm 2020 khiến nguồn dữ liệu của hai mốc chưa thể ghép thành một chuỗi so sánh đồng nhất.

**v7**

> Sau khi ban quản lý cụm cống thử nghiệm lịch đóng mở theo con nước triều vào tháng 3 năm 2024 và trình phương án lên sở nông nghiệp xem xét phê duyệt quy trình vận hành liên huyện, độ mặn nội đồng tháng 4 giảm so với tháng 2 nhưng diễn ra đồng thời với lượng mưa thượng nguồn vượt mức trung bình nhiều năm. Do đó, biến động giảm mặn này chưa thể quy trực tiếp cho lịch vận hành thử nghiệm, trong khi dữ liệu độ mặn năm 2024 thu từ cảm biến đặt ở tầng nước sâu hơn điểm đo thủ công năm 2020 cũng chưa cho phép ghép nối thành chuỗi so sánh đồng nhất giữa hai mốc đo.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 6 · v6 7 · v7 7

v7 viết 'trình phương án lên sở nông nghiệp xem xét phê duyệt' làm mờ ranh giới thẩm quyền, dư chữ 'giữa hai mốc đo' ở cuối câu hai và câu đầu kể nối theo 'Sau khi...'; v4 viết 'trình phương án để sở nông nghiệp phê duyệt... theo thẩm quyền' chưa tách rõ trạng thái mới trình, nhồi bốn tầng ý vào câu đầu quá dài và còn pha nét thuật lại; v6 nối thô 'trình sở nông nghiệp là cơ quan có thẩm quyền', lặp 'tháng 4', dư chữ ở 'nguồn dữ liệu của hai mốc chưa thể ghép thành một chuỗi' và tổ chức đoạn còn dàn theo 'trong khi... Hơn nữa'.

**Phiếu 2** · v4 5 · v6 4 · v7 7

v4 dùng “quy kết riêng” lệch sắc thái, từ nối “Mặt khác” chưa chuẩn cho hai giới hạn cùng chiều, cụm “trình phương án để sở nông nghiệp phê duyệt” dễ gợi nghĩa đã duyệt, câu 1 nhồi quá nhiều mệnh đề thời gian–mục đích–nhượng bộ–kết quả và thiên về kể nối đuôi; v6 dùng “quy kết”, từ nối văn dịch “Hơn nữa”, cụm thô “trình sở nông nghiệp là cơ quan có thẩm quyền”, câu 1 dài 70 chữ nhồi thẩm quyền với độ mặn–mưa bằng “trong khi” và ghép cơ học các mảnh tư liệu thiếu trục tiểu kết; v7 gợn cụm hành chính “xem xét phê duyệt”, câu 2 ghép hai giới hạn khác loại bằng “trong khi” và câu 1 vẫn thiên về thuật lại diễn biến theo tháng.

### Chất lượng khoa học

**Phiếu 1** · v4 9 · v6 8 · v7 8

v7 bị trừ thành phần 1 do cụm "trình phương án lên sở nông nghiệp xem xét phê duyệt" làm mờ tư cách sở nông nghiệp là cơ quan có thẩm quyền phê duyệt và cụm "lượng mưa thượng nguồn vượt mức trung bình" lược mất mốc "tháng 4"; v6 bị trừ thành phần 1 do gộp "thử nghiệm lịch đóng mở... và trình phương án" thành "Phương án đóng mở... thử nghiệm" kèm chi tiết trạng thái ngoài tư liệu, trừ thành phần 2 do cụm "mới dừng ở bước trình" tự suy đoán phương án chưa được phê duyệt; v4 bị trừ thành phần 1 do cụm "lượng mưa thượng nguồn vượt mức trung bình nhiều năm" lược mất mốc xác định trực tiếp "tháng 4" của lượng mưa trong tư liệu.

**Phiếu 2** · v4 9 · v6 9 · v7 8

v6 trừ mục 2 do cụm mới dừng ở bước trình sở nông nghiệp tự suy đoán trạng thái chưa phê duyệt ngoài dữ kiện tháng 3; v4 trừ mục 1 do lược mốc tháng 4 ngay sau cụm lượng mưa thượng nguồn; v7 trừ mục 1 do lược mốc tháng 4 sau cụm lượng mưa thượng nguồn và làm mờ xác nhận thẩm quyền của sở nông nghiệp ở cụm trình phương án lên sở nông nghiệp xem xét phê duyệt.

## J · Phố đi bộ

**v4**

> Tại tuyến phố đi bộ cuối tuần thí điểm gồm 95 hộ kinh doanh nhiều ngành nghề, tỷ lệ 70% hộ tăng doanh thu chỉ tính trên 30 cửa hàng đồ uống mặt tiền trong bối cảnh báo cáo quan sát thực địa ghi nhận “lượng khách vãng lai tăng mạnh vào tối thứ bảy nhưng tập trung ở hai đoạn đầu tuyến”[3], nên chưa thể mở rộng thành nhận định đa số hộ kinh doanh trên tuyến đều tăng thu nhập. Trong ba tháng thí điểm, số vụ va chạm giao thông của phường tuy giảm so với quý trước nhưng trùng thời điểm công an phường lập thêm chốt kiểm tra nồng độ cồn ở các tuyến giáp ranh, do đó chưa đủ cơ sở khẳng định không gian đi bộ trực tiếp kéo giảm va chạm giao thông trên toàn phường.

**v6**

> Khảo sát tại tuyến phố đi bộ thí điểm cho thấy tỷ lệ 70% hộ tăng doanh thu chỉ tính trên 30 cửa hàng đồ uống mặt tiền trong tổng số 95 hộ kinh doanh nhiều ngành nghề, phù hợp với ghi nhận của báo cáo quan sát thực địa rằng “lượng khách vãng lai tăng mạnh vào tối thứ bảy nhưng tập trung ở hai đoạn đầu tuyến”[3]. Trong cùng ba tháng thí điểm, số vụ va chạm giao thông trong phường giảm so với quý trước nhưng diễn ra song song với việc công an phường lập thêm chốt kiểm tra nồng độ cồn ở các tuyến giáp ranh, do đó chưa thể kết luận phố đi bộ trực tiếp kéo giảm va chạm giao thông trên địa bàn.

**v7**

> Trong tổng số 95 hộ kinh doanh nhiều ngành nghề tại tuyến phố đi bộ thí điểm, kết quả 70% hộ tăng doanh thu chỉ tính riêng trên nhóm 30 cửa hàng đồ uống mặt tiền, còn báo cáo quan sát thực địa cũng ghi nhận “lượng khách vãng lai tăng mạnh vào tối thứ bảy nhưng tập trung ở hai đoạn đầu tuyến”[3]. Mặt khác, số vụ va chạm giao thông trong phường qua ba tháng thí điểm giảm so với quý trước trong bối cảnh công an phường lập thêm chốt kiểm tra nồng độ cồn ở các tuyến giáp ranh, nên chưa đủ cơ sở kết luận mô hình phố đi bộ đã giúp đa số hộ kinh doanh tăng thu nhập hay trực tiếp kéo giảm va chạm giao thông trên toàn phường.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 7 · v6 8 · v7 5

v4 dùng 'trong bối cảnh báo cáo quan sát thực địa ghi nhận' lệch quan hệ nghĩa, đổi chữ gượng 'không gian đi bộ', câu đầu dài và còn bám lối bác bỏ trực tiếp câu thô; v6 câu hai hơi dài ở 'diễn ra song song với việc công an phường...' và câu một mới nêu mẫu số 30 trên 95 mà chưa khép rõ giới hạn khái quát cho toàn tuyến; v7 dùng 'trong bối cảnh công an phường lập thêm chốt' khuôn sáo và câu hai đặt kết luận 'giúp đa số hộ kinh doanh tăng thu nhập' sau vế va chạm giao thông làm rối trục lập luận.

**Phiếu 2** · v4 6 · v6 7 · v7 6

v6 dùng “diễn ra song song” hơi thông tục, hai câu đều hơi dài nhiều vế phụ và câu kết chỉ khép riêng vế va chạm giao thông mà bỏ ngỏ nhận định khái quát về doanh thu 95 hộ kinh doanh; v7 gợn từ nối “Mặt khác” chưa đắt, câu 2 mắc lỗi cú pháp–chuyển ý khi vế trước chỉ nêu giao thông và chốt nồng độ cồn nhưng vế kết “nên chưa đủ cơ sở kết luận” lại gộp cả thu nhập hộ kinh doanh làm gãy mạch chứng cứ – kết luận; v4 dùng “trong bối cảnh báo cáo quan sát thực địa ghi nhận” lệch quan hệ nghĩa của từ “bối cảnh”, câu 1 dài trên 60 chữ lặp khuôn câu song hành với câu 2 và mới phản biện từng vế rời chứ chưa tổng hợp chung đợt thí điểm.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v6 8 · v7 9

v6 bị trừ thành phần 2 do cụm "phù hợp với ghi nhận của báo cáo quan sát thực địa" tự gán mối liên hệ giữa 30 cửa hàng đồ uống mặt tiền với vị trí "hai đoạn đầu tuyến", trừ thành phần 3 do bỏ sót tiểu kết bác bỏ nhận định "giúp đa số hộ kinh doanh tăng thu nhập" của đoạn thô; v7 bị trừ thành phần 2 do câu hai dùng cấu trúc "Mặt khác... nên chưa đủ cơ sở kết luận mô hình phố đi bộ đã giúp đa số hộ kinh doanh tăng thu nhập hay..." gắn kết luận về thu nhập làm hệ quả của tiền đề va chạm giao thông và chốt nồng độ cồn; v4 giữ chuẩn xác mọi số liệu, mẫu số, trích dẫn [3] và bác bỏ tách bạch cả hai nhận định vượt căn cứ của đoạn thô nên đạt điểm tối đa.

**Phiếu 2** · v4 10 · v6 8 · v7 9

v7 trừ mục 2 do câu hai dùng dữ kiện giao thông và chốt nồng độ cồn để dẫn tới kết luận nên chưa đủ cơ sở kết luận mô hình phố đi bộ đã giúp đa số hộ kinh doanh tăng thu nhập làm lệch quan hệ chứng cứ và nhận định; v4 đạt tối đa; v6 trừ mục 2 do cụm phù hợp với ghi nhận tự gán liên hệ giữa 30 cửa hàng đồ uống mặt tiền với hai đoạn đầu tuyến và trừ mục 3 do chưa bác bỏ trực diện nhận định đa số hộ kinh doanh tăng thu nhập.

## K · Tư liệu đào kênh

**v4**

> Hồ sơ đào kênh năm 1904 không chỉ cho thấy độ vênh về tính chất huy động nhân lực giữa cụm “tạm trưng dân phu” trong công văn gốc chữ Hán với cách dịch “lao dịch định kỳ” ở bản tiếng Pháp lưu kèm, mà còn xác nhận tri huyện chỉ lập danh sách phân bổ nhân công trình công sứ tỉnh chứ không tự quyết mức miễn giảm. Đến năm 1912, mặc dù sổ thu thuế thủy lợi vẫn liệt kê đúng sáu tổng như năm 1904, việc thất lạc sổ kế toán giai đoạn 1905–1911 khiến sự trùng khớp giữa hai mốc đầu cuối chưa đủ căn cứ để khẳng định mức đóng góp được duy trì liên tục trong suốt thời kỳ 1904–1912.

**v6**

> Hồ sơ đào kênh năm 1904 phản ánh sự khác biệt về tính chất huy động nhân lực khi cụm “tạm trưng dân phu” trong công văn gốc chữ Hán được bản dịch tiếng Pháp lưu kèm diễn đạt thành “lao dịch định kỳ”, đồng thời cho thấy tri huyện chỉ lập danh sách phân bổ nhân công trình công sứ tỉnh chứ không có quyền tự quyết mức miễn giảm. Mặc dù sổ thu thuế thủy lợi năm 1912 vẫn liệt kê đúng sáu tổng như năm 1904, việc thất lạc sổ kế toán giai đoạn 1905–1911 khiến tư liệu hiện còn chưa đủ căn cứ xác định mức đóng góp này có được duy trì liên tục qua các năm hay không.

**v7**

> Đối chiếu hồ sơ đào kênh năm 1904 cho thấy sự khác biệt về tính chất huy động nhân lực giữa cụm “tạm trưng dân phu” trong công văn gốc chữ Hán với cách diễn đạt “lao dịch định kỳ” ở bản dịch tiếng Pháp lưu kèm, đồng thời xác nhận tri huyện chỉ lập danh sách phân bổ nhân công trình công sứ tỉnh chứ không tự quyết mức miễn giảm. Mặc dù sổ thu thuế thủy lợi năm 1912 vẫn liệt kê đúng sáu tổng như năm 1904, việc thất lạc sổ kế toán giai đoạn 1905–1911 khiến tư liệu lưu trữ hiện chưa đủ căn cứ xác định mức đóng góp này có được duy trì liên tục suốt thời kỳ giữa hai mốc hay không.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 8 · v6 7 · v7 8

v6 dùng 'tư liệu hiện còn' hơi gợn so với tư liệu hiện có, câu đầu ghép dài 'khi cụm... đồng thời cho thấy' và mức khái quát còn sát trình tự dữ kiện; v7 câu đầu dài và cuối câu hai hơi thừa chữ ở 'suốt thời kỳ giữa hai mốc', câu đầu mới dừng ở tổng hợp sát bề mặt hồ sơ; v4 dùng từ 'độ vênh' hơi khẩu ngữ so với văn phong sử học và câu hai hơi dư chữ ở 'trong suốt thời kỳ 1904–1912'.

**Phiếu 2** · v4 6 · v6 7 · v7 7

v7 hơi thừa chữ ở “suốt thời kỳ giữa hai mốc”, câu 1 ghép đối sánh thuật ngữ Hán–Pháp với thẩm quyền tri huyện bằng “đồng thời” làm câu nặng và mới điểm tuần tự ba mảnh lưu trữ chưa khái quát chung cơ chế huy động; v4 dùng “độ vênh” mang sắc thái khẩu ngữ, cụm “khiến sự trùng khớp... chưa đủ căn cứ để khẳng định” lệch kết hợp từ, áp khuôn “không chỉ... mà còn” gượng ép cho hai ý độc lập và vẫn triển khai theo lối ghép ba chi tiết; v6 gợn cụm lửng nghĩa “tư liệu hiện còn chưa đủ căn cứ”, câu 1 kéo dài nối hai bình diện dịch thuật và phân cấp hành chính bằng “đồng thời” và trình bày tuần tự theo dữ kiện đề thiếu ý khái quát đóng đoạn.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v6 9 · v7 9

v4 bảo toàn chính xác đối sánh dịch thuật Hán - Pháp, thẩm quyền tri huyện với công sứ tỉnh và tách bạch sự trùng khớp danh sách sáu tổng với khoảng trống dữ liệu về mức đóng góp nên đạt điểm tối đa; v6 bị trừ thành phần 2 do đẩy cụm "chứ không tự quyết" trong văn bản thành khẳng định quy chế "chứ không có quyền tự quyết" và dùng cụm "mức đóng góp này" ngầm giả định việc liệt kê sáu tổng đã xác lập một mức đóng góp cụ thể chung giữa hai mốc; v7 bị trừ thành phần 2 do cụm "mức đóng góp này" quy chiếu ngược về dữ kiện liệt kê sáu tổng, làm mờ ranh giới giữa sự trùng khớp danh sách sáu tổng với việc tồn tại một mức đóng góp xác định ở hai năm 1904 và 1912.

**Phiếu 2** · v4 10 · v6 8 · v7 9

v6 trừ mục 1 do cụm mức đóng góp này quy chiếu nhầm danh sách sáu tổng thành mức đóng góp và trừ mục 2 do cụm không có quyền tự quyết đẩy nhẹ ghi nhận không tự quyết trong văn bản thành khẳng định quy chế; v7 trừ mục 1 do cụm mức đóng góp này đánh đồng việc liệt kê sáu tổng với định lượng đóng góp; v4 đạt tối đa.

## L · Truyền dạy hát nghi lễ

**v4**

> Việc nghệ nhân hai làng A và B cùng lưu giữ bảy làn điệu có tên gọi trùng khớp nhưng lời ca và tiết tấu ở làng B khác biệt đáng kể đã củng cố nhận định rằng “sự tương đồng về tên làn điệu không đồng nghĩa với đồng nhất về cấu trúc âm nhạc”[8], trong khi hồi ức địa phương về hoạt động giao lưu từ thập niên 1970 chưa đủ cơ sở để xác định chiều tiếp nhận giữa hai cộng đồng. Đối với lớp truyền dạy năm 2024, tỷ lệ 50% thanh niên hát trọn bài chỉ tính trên 10 học viên theo hết khóa trong tổng số 28 người đăng ký ban đầu, qua đó cho thấy kết quả này mới đại diện cho nhóm hoàn thành khóa học thay vì toàn bộ học viên đăng ký ban đầu.

**v6**

> Khảo sát tại hai làng A và B ghi nhận nghệ nhân hai nơi cùng lưu giữ bảy làn điệu có tên gọi trùng khớp nhưng khác biệt đáng kể về lời ca và tiết tấu ở làng B, đúng như một công trình đi trước từng nhấn mạnh “sự tương đồng về tên làn điệu không đồng nghĩa với đồng nhất về cấu trúc âm nhạc”[8], trong khi hồi ức địa phương mới chỉ xác nhận hoạt động giao lưu từ thập niên 1970 mà chưa làm rõ chiều tiếp nhận. Tại lớp truyền dạy năm 2024, tỷ lệ 50% thanh niên hát trọn bài chỉ tính trên 10 học viên theo hết khóa trong tổng số 28 người đăng ký ban đầu, nên chỉ phản ánh kết quả của nhóm duy trì đến cuối khóa chứ chưa đại diện cho toàn bộ số người đăng ký.

**v7**

> Kết quả khảo sát bảy làn điệu trùng tên giữa hai làng A và B nhưng khác biệt đáng kể về lời ca, tiết tấu ở làng B đã cụ thể hóa lưu ý của một công trình đi trước khi nhấn mạnh “sự tương đồng về tên làn điệu không đồng nghĩa với đồng nhất về cấu trúc âm nhạc”[8], đồng thời hồi ức địa phương về hoạt động giao lưu từ thập niên 1970 vẫn chưa cho phép xác định chiều tiếp nhận giữa hai làng. Đối với lớp truyền dạy năm 2024, tỷ lệ 50% thanh niên hát trọn bài chỉ tính trên 10 học viên theo hết khóa, nên kết quả này mới phản ánh mức độ tiếp thu của nhóm hoàn thành khóa học chứ chưa thể khái quát cho toàn bộ 28 người đăng ký ban đầu.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 8 · v6 6 · v7 6

v7 chọn từ lệch quan hệ nghĩa ở 'đã cụ thể hóa lưu ý của một công trình đi trước', mở câu hai hơi hành chính 'Đối với lớp truyền dạy', câu đầu ghép dài bằng 'đồng thời' và khái quát câu đầu chưa gọn; v6 dùng 'đúng như một công trình đi trước từng nhấn mạnh' hơi khẩu ngữ, câu đầu lồng ba tầng quá dài và lặp 'đăng ký ban đầu... người đăng ký', toàn đoạn nặng kể lại; v4 mở câu hai hơi hành chính 'Đối với lớp truyền dạy', lặp '28 người đăng ký ban đầu... toàn bộ học viên đăng ký ban đầu' và thừa khuôn nối 'qua đó cho thấy'.

**Phiếu 2** · v4 7 · v6 6 · v7 6

v6 dùng “đúng như một công trình đi trước từng nhấn mạnh” hơi khẩu ngữ, câu 1 dài gần 70 chữ nhồi khảo sát, trích dẫn và hồi ức thập niên 1970 vào một hơi đọc, cuối câu 2 lặp ý đăng ký và phần lớn vẫn kể nối đuôi dữ kiện; v4 mở câu 2 bằng khuôn hành chính “Đối với lớp truyền dạy năm 2024”, dùng cụm nối khuôn mẫu “qua đó cho thấy” khuyết chủ ngữ kèm lặp hai lần cụm “đăng ký ban đầu” trong cùng câu 2 và để hai câu tách rời hai chủ đề thiếu điểm khép chung; v7 dùng “cụ thể hóa lưu ý của một công trình đi trước” lệch quan hệ nghĩa do áp động từ kiểu kho mẫu kèm khuôn “Đối với lớp truyền dạy”, cụm chủ ngữ câu 1 nén định ngữ gượng và hai câu vẫn chia đôi hai mảng dữ liệu chưa gắn thành tiểu kết thống nhất.

### Chất lượng khoa học

**Phiếu 1** · v4 9 · v6 10 · v7 9

v4 bị trừ thành phần 1 do cụm "củng cố nhận định rằng" bỏ sót chủ thể của trích dẫn [8] là "Một công trình đi trước từng nhấn mạnh"; v7 bị trừ thành phần 1 do cụm "Kết quả khảo sát bảy làn điệu trùng tên giữa hai làng A và B" lược mất chủ thể lưu giữ trực tiếp là "nghệ nhân hai nơi"; v6 bảo toàn đầy đủ chủ thể, trích dẫn [8], mẫu số 10 trên 28 người đăng ký ban đầu và các giới hạn về chiều tiếp nhận cũng như phạm vi đại diện nên đạt điểm tối đa.

**Phiếu 2** · v4 9 · v6 10 · v7 9

v7 trừ mục 1 do lược chủ thể nghệ nhân hai nơi cùng lưu giữ ở câu đầu; v6 đạt tối đa; v4 trừ mục 1 do lược chủ thể nguồn một công trình đi trước ở cụm đã củng cố nhận định rằng trước trích dẫn 8.
