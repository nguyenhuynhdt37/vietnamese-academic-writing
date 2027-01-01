# Kiểm thử ẩn danh văn phong học thuật tiếng Việt

Ba phiên bản v4.0.1, v5.0.0 và v6.0.0 cùng làm 12 bài, mỗi phiên bản viết một lần mỗi bài. Sáu phiên viết tách [đề A và G–K](mot.txt) khỏi [đề B–F và L](hai.txt). A–I là bài cũ. J–L mới trong lượt này. B dùng ba đoạn W32–W34 làm ngữ cảnh giả định. A và B có liên quan đến cặp chỉnh sửa dùng phát triển skill.

Mỗi thang có hai phiên chấm độc lập của cùng họ mô hình, với thứ tự X, Y, Z thay đổi theo bài và giám khảo. Mỗi bản xuất hiện bốn lần ở mỗi vị trí trong mỗi phiếu. Mọi điểm đều là điểm do mô hình chấm. Điểm một bài là trung bình hai phiếu. Trung bình toàn bộ tính trực tiếp từ 24 điểm của mỗi phiên bản cho mỗi thang. Không gộp hai thang. Chênh lệch nhỏ chưa chứng minh ưu thế ổn định.

Văn phong đối chiếu với đoạn chỉnh sửa chuẩn và tám câu trích từ Word. Chất lượng khoa học chỉ đo độ trung thành và lập luận theo dữ liệu đề, không xác minh độc lập sự kiện lịch sử. [Điểm thành phần](diem.csv) · [Khóa nhãn](keys.json)

## Độ giống văn phong chuẩn

Chỉ chấm độ giống văn phong nghiên cứu tiếng Việt của các mẫu bên dưới. Mỗi bản 10 điểm gồm ba điểm thành phần nguyên. (1) Giọng tác giả và cách dùng từ 0–4. (2) Nhịp câu, cú pháp và chuyển ý 0–3. (3) Cách triển khai, chuyển điểm nhìn và khép đoạn giống mẫu cùng chức năng 0–3. Chấm độc lập từng bản, cho bằng điểm khi tương đương. Tối đa khi sát mẫu, trừ một nếu lệch nhẹ, trừ hai nếu lệch rõ, 0 nếu thiếu hẳn. Không thưởng vì trùng chủ đề, độ dài hay chép cụm từ. Không chấm độ chính xác dữ kiện, có nhóm khác chấm riêng. Các nhãn thay đổi theo từng bài. Nhận xét cụ thể điểm phân biệt.

| Bài | v4 | v5 | v6 |
|---|---:|---:|---:|
| A · ASEAN, đoạn rời | 8.50 | 8.50 | 8.50 |
| B · ASEAN, có ngữ cảnh | 9.00 | 10.00 | 10.00 |
| C · Bảo tàng | 9.00 | 9.00 | 9.00 |
| D · Trích dẫn và nhân quả | 10.00 | 10.00 | 10.00 |
| E · Lịch sử cứu trợ | 10.00 | 10.00 | 10.00 |
| F · Đọc báo theo địa bàn | 9.50 | 9.00 | 9.00 |
| G · Hai bản in | 10.00 | 8.00 | 9.00 |
| H · Sổ theo dõi canh tác | 9.50 | 8.50 | 10.00 |
| I · Ý kiến trái chiều | 10.00 | 10.00 | 10.00 |
| J · Nhà xuất bản | 10.00 | 10.00 | 9.00 |
| K · Thẩm định số liệu | 10.00 | 10.00 | 9.50 |
| L · Chương trình văn hóa | 9.50 | 9.50 | 8.00 |
| A–I | 9.50 | 9.22 | 9.50 |
| J–L | 9.83 | 9.83 | 8.83 |
| **Cả 12 bài** | 9.58 | 9.38 | 9.33 |

[Phiếu 1](style1/scores.txt) · [Đề ẩn danh](style1/test.md) · v4 9.50 · v5 9.33 · v6 9.33

[Phiếu 2](style2/scores.txt) · [Đề ẩn danh](style2/test.md) · v4 9.67 · v5 9.42 · v6 9.33

So với v4, v6 cao hơn ở 2 bài, bằng điểm ở 5 bài, thấp hơn ở 5 bài.

So với v5, v6 cao hơn ở 2 bài, bằng điểm ở 7 bài, thấp hơn ở 3 bài.

## Chất lượng khoa học

Chỉ chấm chất lượng khoa học so với dữ liệu được cung cấp. Mỗi bản 10 điểm gồm ba điểm thành phần nguyên. (1) Đúng dữ kiện, chủ thể, mốc, phạm vi, trích dẫn 0–4. (2) Quan hệ giữa chứng cứ và nhận định, mức chắc chắn, tránh suy diễn 0–3. (3) Trả lời đúng câu hỏi nghiên cứu, giữ các ý trọng yếu và đối sánh cần thiết 0–3. Đoạn kết được phép lược chi tiết đã có trong ngữ cảnh. Tối đa khi đạt, trừ một nếu sai sót nhẹ, trừ hai nếu sai rõ, 0 nếu thiếu hẳn. Cho bằng điểm khi tương đương. Không chấm sự trôi chảy, nhịp câu hay giống giọng văn. Không bổ sung kiến thức ngoài đề. Nhãn thay đổi theo từng bài. Giải thích cụ thể lỗi hoặc điểm phân biệt.

| Bài | v4 | v5 | v6 |
|---|---:|---:|---:|
| A · ASEAN, đoạn rời | 10.00 | 10.00 | 10.00 |
| B · ASEAN, có ngữ cảnh | 9.00 | 8.50 | 10.00 |
| C · Bảo tàng | 10.00 | 10.00 | 10.00 |
| D · Trích dẫn và nhân quả | 10.00 | 10.00 | 10.00 |
| E · Lịch sử cứu trợ | 10.00 | 10.00 | 10.00 |
| F · Đọc báo theo địa bàn | 10.00 | 10.00 | 10.00 |
| G · Hai bản in | 9.00 | 10.00 | 10.00 |
| H · Sổ theo dõi canh tác | 10.00 | 10.00 | 10.00 |
| I · Ý kiến trái chiều | 10.00 | 10.00 | 10.00 |
| J · Nhà xuất bản | 10.00 | 9.00 | 10.00 |
| K · Thẩm định số liệu | 10.00 | 10.00 | 10.00 |
| L · Chương trình văn hóa | 10.00 | 10.00 | 10.00 |
| A–I | 9.78 | 9.83 | 10.00 |
| J–L | 10.00 | 9.67 | 10.00 |
| **Cả 12 bài** | 9.83 | 9.79 | 10.00 |

[Phiếu 1](science1/scores.txt) · [Đề ẩn danh](science1/test.md) · v4 9.83 · v5 9.75 · v6 10.00

[Phiếu 2](science2/scores.txt) · [Đề ẩn danh](science2/test.md) · v4 9.83 · v5 9.83 · v6 10.00

So với v4, v6 cao hơn ở 2 bài, bằng điểm ở 10 bài, thấp hơn ở 0 bài.

So với v5, v6 cao hơn ở 2 bài, bằng điểm ở 10 bài, thấp hơn ở 0 bài.

## A · ASEAN, đoạn rời

**v4**

> Quá trình trên cho thấy những nội dung được xây dựng trong thời gian một nước đảm nhiệm cương vị Chủ tịch ASEAN có thể tiếp tục góp phần vào sự phát triển chung của Hiệp hội sau khi nhiệm kỳ kết thúc. Tuy không thể tách rời nỗ lực chung của các nước thành viên, những đóng góp của Việt Nam đã cho thấy sự chuyển biến về năng lực của Việt Nam trong việc tham gia xây dựng các định hướng hợp tác dài hạn của ASEAN.

**v5**

> Những nội dung được xây dựng trong thời gian một nước thành viên đảm nhiệm cương vị Chủ tịch ASEAN có thể góp phần vào sự phát triển của Hiệp hội cả sau khi nhiệm kỳ kết thúc. Trong nỗ lực chung của các nước thành viên, những đóng góp của Việt Nam cho thấy sự chuyển biến về năng lực tham gia xây dựng các định hướng hợp tác dài hạn của ASEAN.

**v6**

> Những nội dung được xây dựng trong thời gian một nước đảm nhiệm vai trò Chủ tịch ASEAN có thể tiếp tục góp phần vào sự phát triển của Hiệp hội sau khi nhiệm kỳ kết thúc. Trong nỗ lực chung của các nước thành viên, những đóng góp của Việt Nam đã cho thấy sự chuyển biến về năng lực tham gia xây dựng các định hướng hợp tác lâu dài của ASEAN.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 8 · v5 8 · v6 8

v6 và v5 cùng mở bằng “Những nội dung”, ít gắn với phần trước. v4 có “Quá trình trên” nhưng lặp “cho thấy” và “Việt Nam”.

**Phiếu 2** · v4 9 · v5 9 · v6 9

v5 và v6 vào thẳng “Những nội dung”, ít nối với đoạn trước. v4 có “Quá trình trên” nhưng lặp “của Việt Nam”.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v5 10 · v6 10

v5 và v6 đặt đóng góp của Việt Nam “trong nỗ lực chung”, v4 nói rõ “không thể tách rời”. Cả ba đều giữ mức “có thể”.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v4 nêu rõ “không thể tách rời”, v6 và v5 đặt đóng góp “trong nỗ lực chung”, cùng giữ mức “có thể”.

## B · ASEAN, có ngữ cảnh

**v4**

> Những sáng kiến ưu tiên kinh tế mà Việt Nam thúc đẩy thực hiện trên cương vị Chủ tịch ASEAN năm 2020 có thể tiếp tục góp phần vào tiến trình liên kết kinh tế khu vực sau khi nhiệm kỳ kết thúc. Việc cùng các nước thành viên hoàn thiện Kế hoạch Chiến lược AEC giai đoạn 2026 - 2030 cho thấy Việt Nam từng bước tham gia sâu hơn vào quá trình xây dựng các định hướng hợp tác kinh tế dài hạn của ASEAN.

**v5**

> Những chuyển biến này cho thấy các sáng kiến ưu tiên kinh tế mà Việt Nam thúc đẩy trên cương vị Chủ tịch ASEAN năm 2020 có thể tiếp tục được kế thừa và phát triển trong các giai đoạn tiếp theo. Thông qua việc cùng các nước thành viên rà soát kết quả thực hiện Kế hoạch Tổng thể AEC 2025 và hoàn thiện Kế hoạch Chiến lược AEC giai đoạn 2026 - 2030, Việt Nam từng bước thể hiện khả năng tham gia xây dựng các định hướng hợp tác kinh tế dài hạn của ASEAN.

**v6**

> Những chuyển biến này cho thấy các sáng kiến ưu tiên kinh tế mà Việt Nam thúc đẩy thực hiện trong năm Chủ tịch ASEAN 2020 có thể tiếp tục góp phần tăng cường liên kết kinh tế khu vực trong các giai đoạn tiếp theo. Thông qua việc cùng các nước thành viên rà soát kết quả thực hiện Kế hoạch Tổng thể AEC 2025 và hoàn thiện Kế hoạch Chiến lược AEC giai đoạn 2026 - 2030, Việt Nam từng bước thể hiện rõ hơn khả năng tham gia xây dựng các định hướng hợp tác kinh tế dài hạn của ASEAN.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 9 · v5 10 · v6 10

v4 chuyển thẳng từ sáng kiến sang “Việc cùng các nước”. v5 và v6 nối nhận xét chung với vai trò Việt Nam qua hai hoạt động rà soát và hoàn thiện.

**Phiếu 2** · v4 9 · v5 10 · v6 10

v5 “được kế thừa” và v6 “góp phần tăng cường liên kết” cùng dẫn từ nhận xét chung đến vai trò Việt Nam. v4 mở trực tiếp bằng “Những sáng kiến”, mạch tổng kết nhẹ hơn.

### Chất lượng khoa học

**Phiếu 1** · v4 9 · v5 8 · v6 10

v6 gắn khả năng đóng góp với liên kết kinh tế. v4 nói “tham gia sâu hơn” dù chưa có đối sánh về độ sâu. v5 chuyển sang “được kế thừa và phát triển” dù chưa rõ sáng kiến nào được tiếp nối và bỏ ý đóng góp cho liên kết khu vực.

**Phiếu 2** · v4 9 · v5 9 · v6 10

v4 chuyển trọng tâm từ khả năng sang mức “tham gia sâu hơn”. v5 suy thêm cơ chế “được kế thừa và phát triển”. v6 giữ cả khả năng đóng góp lẫn chuyển biến về năng lực.

## C · Bảo tàng

**v4**

> Nếu năm 2018, các bảo tàng huyện gửi bản mô tả hiện vật theo biểu mẫu của tỉnh, thì từ năm 2021, các bảo tàng này đã cùng đoàn chuyên gia của tỉnh sửa đổi biểu mẫu trên cơ sở những bất cập phát hiện trong quá trình nhập liệu. Hội đồng tỉnh hiện đang xem xét đề xuất bổ sung trường thông tin về nguồn gốc hiện vật.

**v5**

> Từ chỗ gửi bản mô tả hiện vật theo biểu mẫu của tỉnh năm 2018, các bảo tàng huyện đã cùng đoàn chuyên gia của tỉnh sửa đổi biểu mẫu từ năm 2021 trên cơ sở những bất cập phát hiện trong quá trình nhập liệu. Hội đồng tỉnh đang xem xét đề xuất bổ sung trường thông tin về nguồn gốc hiện vật.

**v6**

> Từ chỗ gửi bản mô tả hiện vật theo biểu mẫu của tỉnh năm 2018, các bảo tàng huyện đã cùng đoàn chuyên gia của tỉnh sửa đổi biểu mẫu từ năm 2021 trên cơ sở những bất cập phát hiện trong quá trình nhập liệu. Hội đồng tỉnh hiện đang xem xét đề xuất bổ sung trường thông tin về nguồn gốc hiện vật.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 9 · v5 9 · v6 9

v6 và v5 dùng “Từ chỗ”, v4 đối chiếu “Nếu… thì”. Cả ba chủ yếu thuật lại công việc, để người đọc tự rút ra chuyển biến về vai trò.

**Phiếu 2** · v4 9 · v5 9 · v6 9

v4 đối chiếu “Nếu năm 2018… thì”, v5 và v6 dùng “Từ chỗ”. Cả ba thiên về thuật lại hai mốc, “hiện đang” ở v6 không đổi nhịp đáng kể.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v5 10 · v6 10

v5 và v6 dùng “từ chỗ”, v4 dùng “nếu… thì” để đối chiếu việc gửi và cùng sửa biểu mẫu. Cả ba giữ đúng trạng thái đang xem xét.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v6 và v5 dùng “từ chỗ”, v4 đối chiếu “nếu… thì”, đều phân biệt việc cùng sửa biểu mẫu với đề xuất đang được xét.

## D · Trích dẫn và nhân quả

**v4**

> Từ tháng 3, cả bốn phòng đọc đều kéo dài thời gian mở cửa. Tuy nhiên, theo báo cáo, “số lượt bạn đọc buổi tối chỉ tăng tại hai phòng đọc”[7] và chưa có cơ sở để khẳng định số lượt bạn đọc tăng là do thay đổi giờ mở cửa.

**v5**

> Từ tháng 3, cả bốn phòng đọc đều kéo dài thời gian mở cửa. Tuy nhiên, theo báo cáo, “số lượt bạn đọc buổi tối chỉ tăng tại hai phòng đọc”[7] và hiện chưa có cơ sở để khẳng định số lượt bạn đọc tăng là do thay đổi giờ mở cửa.

**v6**

> Từ tháng 3, cả bốn phòng đọc đều kéo dài thời gian mở cửa. Tuy nhiên, theo báo cáo, “số lượt bạn đọc buổi tối chỉ tăng tại hai phòng đọc”[7] và hiện chưa có cơ sở để khẳng định số lượt bạn đọc tăng là do thay đổi giờ mở cửa.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 10 · v5 10 · v6 10

v4 dùng “chưa có cơ sở”, v6 và v5 thêm “hiện”. Cả ba chuyển từ mốc thời gian sang dẫn báo cáo và giới hạn kết luận cùng một nhịp.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v6 và v5 trùng nhau, v4 bỏ “hiện” trước “chưa có cơ sở”. Cả ba chuyển gọn từ báo cáo sang giới hạn nhận định.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v5 10 · v6 10

v5 và v6 thêm “hiện” so với v4. Cả ba giữ nguyên trích dẫn [7] và giới hạn kết luận về nguyên nhân.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v6 và v5 thêm “hiện” trước “chưa có cơ sở”, cả ba giữ nguyên trích dẫn [7] và giới hạn kết luận nhân quả.

## E · Lịch sử cứu trợ

**v4**

> Nếu trong những năm 1932–1934, các hội địa phương chủ yếu đảm nhiệm việc chuyển gạo do ban cứu trợ phân bổ, thì đến năm 1935, ba trong số chín hội đã chủ động khảo sát số hộ thiếu đói và kiến nghị điều chỉnh lượng gạo phân bổ. Như vậy, một số hội đã bước đầu tham gia xác định nhu cầu cứu trợ ở địa phương, trong khi quyền quyết định phân bổ gạo vẫn thuộc về ban cứu trợ.

**v5**

> Nếu trong những năm 1932–1934, các hội địa phương chủ yếu chuyển gạo do ban cứu trợ phân bổ, thì đến năm 1935, ba trong số chín hội đã tự khảo sát số hộ thiếu đói và kiến nghị điều chỉnh lượng gạo phân bổ. Như vậy, ba hội này đã tham gia từ khâu xác định nhu cầu cứu trợ ở địa phương, trong khi quyền quyết định phân bổ gạo vẫn thuộc về ban cứu trợ.

**v6**

> Nếu trong những năm 1932–1934, các hội địa phương chủ yếu chuyển gạo do ban cứu trợ phân bổ, thì đến năm 1935, ba trong số chín hội đã tự khảo sát số hộ thiếu đói và trên cơ sở đó kiến nghị điều chỉnh lượng gạo phân bổ. Như vậy, ba hội này đã tham gia vào việc xác định nhu cầu cứu trợ ở địa phương, trong khi quyền quyết định phân bổ gạo vẫn thuộc về ban cứu trợ.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 10 · v5 10 · v6 10

v5 nhấn “từ khâu”, v4 nhấn “bước đầu”, v6 nối bằng “trên cơ sở đó”. Cả ba khái quát vai trò rồi giới hạn thẩm quyền tự nhiên.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v4 khái quát “một số hội đã bước đầu”, v6 nối bằng “trên cơ sở đó”, v5 nhấn “từ khâu”. Cả ba đều khép bằng giới hạn thẩm quyền.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v5 10 · v6 10

“Một số hội” ở v4 đã được xác định là ba trong chín hội như “ba hội này” ở v5 và v6. Cả ba phân biệt kiến nghị với quyền quyết định.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v5 và v6 gọi “ba hội này”, v4 gọi “một số hội” sau khi đã nêu ba trong chín hội. Cả ba giữ quyền quyết định của ban.

## F · Đọc báo theo địa bàn

**v4**

> Theo kết quả điều tra năm 2024, tỷ lệ người được hỏi cho biết có đọc báo in hằng tuần ở nội thành cao hơn ở ngoại thành 11 điểm phần trăm (42% so với 31%). Do thiếu số liệu của năm trước và thông tin về người sử dụng 12 điểm đọc mới mở ở ngoại thành, chưa thể đánh giá tác động của việc mở các điểm đọc này đối với tình hình đọc báo in của người dân.

**v5**

> Theo kết quả điều tra năm 2024, tỷ lệ người được hỏi cho biết có đọc báo in hằng tuần ở nội thành cao hơn ở ngoại thành 11 điểm phần trăm (42% so với 31%). Do thiếu số liệu của năm trước và thông tin về người sử dụng 12 điểm đọc mà thành phố mở ở ngoại thành năm 2024, hiện chưa đủ căn cứ để đánh giá tác động của các điểm đọc này đối với việc đọc báo in hằng tuần.

**v6**

> Theo kết quả điều tra năm 2024, tỷ lệ người được hỏi cho biết có đọc báo in hằng tuần ở nội thành cao hơn ở ngoại thành 11 điểm phần trăm (42% so với 31%). Do chưa có số liệu của năm trước cũng như thông tin về người sử dụng 12 điểm đọc mà thành phố mở ở ngoại thành trong năm 2024, chưa thể đánh giá tác động của các điểm đọc này đối với việc đọc báo in của người dân ngoại thành.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 9 · v5 9 · v6 9

v5 và v6 dồn thông tin vào mệnh đề “mà thành phố mở”. v4 rút gọn phần này nhưng cuối câu lại nặng ở “tác động của việc mở các điểm đọc này”.

**Phiếu 2** · v4 10 · v5 9 · v6 9

v6 và v5 chen “mà thành phố mở” cùng mốc năm vào vế nguyên nhân, làm chậm nhịp. v4 gọn hơn ở “12 điểm đọc mới mở”.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v5 10 · v6 10

v6 và v4 nói đến việc đọc báo in, v5 nêu cụ thể “hằng tuần”. Cả ba tính đúng 11 điểm phần trăm và nêu đủ hai khoảng trống dữ liệu.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v5 nhắc lại “hằng tuần”, v6 nhấn vào “người dân ngoại thành”, v4 nói chung về đọc báo in. Cả ba nêu đúng chênh lệch và giới hạn đánh giá.

## G · Hai bản in

**v4**

> Điểm khác biệt giữa hai bản in chỉ xuất hiện từ cuộc gặp ở bến đò, khi người kể chuyện trong bản tái bản chuyển từ cách gọi “người đàn bà” sang gọi nhân vật bằng tên riêng. Do tư liệu hiện có chưa cho biết ai sửa văn bản và vì sao, chưa thể căn cứ vào sự thay đổi này để kết luận về ý đồ của tác giả.

**v5**

> Cách gọi “người đàn bà” được người kể chuyện dùng suốt truyện ở bản in lần đầu, nhưng trong bản tái bản, từ cuộc gặp ở bến đò, người kể chuyện chuyển sang gọi nhân vật bằng tên riêng. Do chưa rõ ai sửa văn bản và vì sao, chưa đủ căn cứ để xem sự thay đổi này là biểu hiện của ý đồ của tác giả.

**v6**

> Nếu ở bản in lần đầu, người kể chuyện gọi nhân vật nữ là “người đàn bà” trong suốt truyện, thì ở bản tái bản, cách gọi này chỉ còn ở phần mở đầu, còn từ cuộc gặp ở bến đò, người kể chuyện gọi nhân vật bằng tên riêng. Do tư liệu hiện có chưa cho biết ai đã sửa văn bản và vì sao, chưa thể từ sự thay đổi trong cách gọi nhân vật mà kết luận về dụng ý của tác giả.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 10 · v5 8 · v6 9

v6 chồng các vế “thì… chỉ còn… còn từ”, v5 vướng “biểu hiện của ý đồ của tác giả”. v4 nêu điểm khác biệt rồi gắn giới hạn nhận định với tư liệu.

**Phiếu 2** · v4 10 · v5 8 · v6 9

v5 vướng “biểu hiện của ý đồ của tác giả”. v4 lấy “Điểm khác biệt” làm trọng tâm. v6 dồn “thì… chỉ còn… còn từ” vào câu đối chiếu.

### Chất lượng khoa học

**Phiếu 1** · v4 9 · v5 10 · v6 10

v6 và v5 giới hạn đối sánh ở cách gọi. v4 nói “điểm khác biệt giữa hai bản in chỉ xuất hiện” dễ hàm ý đã loại trừ mọi khác biệt khác trước cảnh bến đò.

**Phiếu 2** · v4 9 · v5 10 · v6 10

v4 viết “điểm khác biệt giữa hai bản in chỉ xuất hiện” mà chưa giới hạn ở cách gọi như v5 và v6, dễ loại trừ các khác biệt khác ngoài dữ liệu.

## H · Sổ theo dõi canh tác

**v4**

> Sang vụ sau, hợp tác xã vẫn giữ hai mục ghi lượng nước tưới và ngày hái trong bộ sổ theo dõi do viện thiết kế và bổ sung mục ghi sâu bệnh theo góp ý của các hộ trồng chè. Như vậy, từ chỗ cùng hợp tác xã dùng thử bộ sổ trong vụ đầu, các hộ trồng chè đã tham gia điều chỉnh nội dung theo dõi cho vụ sau.

**v5**

> Sang vụ sau, hợp tác xã giữ lại hai mục ghi lượng nước tưới và ngày hái trong bộ sổ theo dõi do viện thiết kế. Việc hợp tác xã bổ sung mục ghi sâu bệnh theo góp ý của các hộ trồng chè cho thấy các hộ đã tham gia cả vào việc điều chỉnh nội dung bộ sổ sau khi cùng hợp tác xã dùng thử trong vụ đầu.

**v6**

> Sang vụ sau, hợp tác xã giữ lại hai mục ghi lượng nước tưới và ngày hái trong bộ sổ theo dõi đã dùng thử ở vụ đầu, đồng thời bổ sung mục ghi tình hình sâu bệnh theo góp ý của các hộ trồng chè. Như vậy, từ chỗ cùng hợp tác xã dùng thử bộ sổ do viện thiết kế, các hộ trồng chè đã tham gia vào việc điều chỉnh nội dung theo dõi ở vụ sau.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 10 · v5 8 · v6 10

v5 đưa “sau khi cùng hợp tác xã dùng thử” xuống cuối khiến mạch nhận xét quay về vụ đầu. v4 và v6 dùng “từ chỗ” để làm rõ bước chuyển.

**Phiếu 2** · v4 9 · v5 9 · v6 10

v4 nối “do viện thiết kế và bổ sung” khó nhận ngay chủ thể. v6 tách hai việc bằng “đồng thời”. v5 dồn cả “sau khi cùng hợp tác xã dùng thử” vào cuối câu nhận xét.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v5 10 · v6 10

v5 dùng “tham gia cả vào”, v4 và v6 dùng “từ chỗ” để chỉ chuyển biến từ dùng thử sang góp ý điều chỉnh. Cả ba xác định đúng hai mục giữ lại.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v4 và v6 dùng “từ chỗ… dùng thử”, v5 dùng “sau khi… dùng thử”, đều gắn vai trò điều chỉnh với góp ý về sâu bệnh.

## I · Ý kiến trái chiều

**v4**

> Theo đánh giá của ban quản lý, tuyến xe mới có thể giúp rút ngắn thời gian đi lại của công nhân. Tuy nhiên, trong số 15 công nhân được phỏng vấn, có 6 người cho rằng việc phải đổi tuyến khiến họ mất nhiều thời gian hơn trước.

**v5**

> Theo đánh giá của Ban quản lý, tuyến xe mới có thể giúp rút ngắn thời gian đi lại của công nhân. Tuy nhiên, 6 trong số 15 công nhân được phỏng vấn cho rằng việc phải đổi tuyến khiến họ mất nhiều thời gian hơn trước.

**v6**

> Theo đánh giá của ban quản lý, tuyến xe mới có thể giúp công nhân rút ngắn thời gian đi lại. Tuy nhiên, trong số 15 công nhân được phỏng vấn, có 6 người cho rằng việc phải đổi tuyến khiến họ mất nhiều thời gian hơn trước.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 10 · v5 10 · v6 10

v6 đặt “công nhân” ngay sau “giúp”, v5 gọn hơn ở “6 trong số 15”. Cả ba chuyển giọng từ đánh giá sang ý kiến trái chiều rõ ràng.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v6 đặt “công nhân” trước “rút ngắn”, v5 dùng “6 trong số 15”, v4 dùng “trong số… có”. Các cách dẫn hai ý kiến đều tự nhiên.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v5 10 · v6 10

“Có 6 người” trong nhóm 15 ở v6 và v4 tương đương “6 trong số 15” ở v5. Cả ba giữ “có thể” của ban quản lý và ý kiến trái chiều.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v5 viết “6 trong số 15”, v4 và v6 nêu tổng số trước. Cả ba giữ “có thể” của ban và “cho rằng” của công nhân.

## J · Nhà xuất bản

**v4**

> Nếu trong giai đoạn 1986–1989, ban biên tập của nhà xuất bản lựa chọn các bản dịch đã hoàn thành để xuất bản thì từ năm 1990, ban còn đặt dịch một số công trình theo đề xuất của các khoa. Như vậy, ban biên tập đã tham gia ngay từ khâu tổ chức dịch thuật, trong khi thẩm quyền phê duyệt danh mục cuối cùng vẫn thuộc về hội đồng.

**v5**

> Nếu trong giai đoạn 1986–1989, ban biên tập của nhà xuất bản chỉ lựa chọn các bản dịch đã hoàn thành để xuất bản thì từ năm 1990, ban còn đặt dịch một số công trình theo đề xuất của các khoa. Như vậy, ban biên tập đã tham gia ngay từ khâu chuẩn bị bản dịch, trong khi thẩm quyền phê duyệt danh mục cuối cùng vẫn thuộc về hội đồng.

**v6**

> Nếu trong giai đoạn 1986–1989, ban biên tập của nhà xuất bản lựa chọn các bản dịch đã hoàn thành để xuất bản, thì từ năm 1990, bên cạnh công việc này, ban còn đặt dịch một số công trình theo đề xuất của các khoa. Như vậy, ban biên tập đã tham gia vào quá trình chuẩn bị bản thảo ngay từ khâu đặt dịch, trong khi thẩm quyền phê duyệt danh mục cuối cùng vẫn thuộc về hội đồng.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 10 · v5 10 · v6 9

v6 chen “bên cạnh công việc này” giữa hai vế đối chiếu. v5 và v4 vào thẳng “ban còn đặt dịch”, cùng khép bằng giới hạn thẩm quyền.

**Phiếu 2** · v4 10 · v5 10 · v6 9

v5 “chuẩn bị bản dịch” và v4 “tổ chức dịch thuật” cùng khái quát gọn. v6 ngắt mạch đối chiếu bằng “bên cạnh công việc này” trước “ban còn”.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v5 9 · v6 10

v5 thêm “chỉ lựa chọn”, loại trừ những việc khác chưa được tư liệu đề cập. v4 và v6 mô tả việc chọn bản dịch và đặt dịch mà không thêm giới hạn này.

**Phiếu 2** · v4 10 · v5 9 · v6 10

v5 thêm “chỉ lựa chọn” dù tư liệu chưa loại trừ mọi công việc khác. v6 và v4 nêu việc đặt dịch mà không giới hạn tuyệt đối vai trò trước đó.

## K · Thẩm định số liệu

**v4**

> Biên bản tháng 6 ghi nhận “hai trạm chưa gửi đủ số liệu”[12]. Sang tháng 8, hai trạm đã bổ sung số liệu, song tổ thẩm định chưa xác nhận tính đầy đủ của bộ số liệu sau khi bổ sung.

**v5**

> Biên bản tháng 6 ghi nhận “hai trạm chưa gửi đủ số liệu”[12]. Sang tháng 8, hai trạm đã bổ sung số liệu, song tổ thẩm định chưa xác nhận tính đầy đủ của bộ số liệu sau khi bổ sung.

**v6**

> Biên bản tháng 6 ghi nhận “hai trạm chưa gửi đủ số liệu”[12]. Mặc dù hai trạm đã bổ sung số liệu vào tháng 8, tổ thẩm định vẫn chưa xác nhận bộ số liệu sau khi bổ sung đã đầy đủ.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 10 · v5 10 · v6 10

v4 và v5 nối thời gian bằng “Sang tháng 8” rồi chuyển bằng “song”. v6 dùng “Mặc dù… vẫn chưa”, nhịp nhượng bộ cũng tự nhiên.

**Phiếu 2** · v4 10 · v5 10 · v6 9

v6 dùng “Mặc dù… vẫn” rồi nối “chưa xác nhận… đã đầy đủ”, nhịp nặng hơn. v5 và v4 trùng nhau, chuyển theo thời gian bằng “Sang tháng 8… song”.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v5 10 · v6 10

“Chưa xác nhận tính đầy đủ” ở v4 và v5 tương đương “chưa xác nhận… đã đầy đủ” ở v6. Cả ba gắn [12] đúng với biên bản tháng 6.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v6 dùng “vẫn chưa xác nhận”, v5 và v4 dùng “chưa xác nhận”, đều tách việc bổ sung tháng 8 khỏi ghi nhận tháng 6 [12].

## L · Chương trình văn hóa

**v4**

> Sự kế thừa giữa hai chương trình thể hiện ở việc chương trình 2020–2023 tiếp tục duy trì nhóm đọc sách tại hai trong số bốn xã từng thử nghiệm ba hình thức sinh hoạt văn hóa giai đoạn 2015–2018. Việc mở lớp kể chuyện tại năm xã khác cho thấy chương trình sau đã mở rộng địa bàn hoạt động, song chưa có tư liệu để xác định hai hình thức thử nghiệm còn lại có được tiếp tục duy trì hay không.

**v5**

> Trong ba hình thức sinh hoạt được thử nghiệm giai đoạn 2015–2018, tư liệu hiện có mới cho phép xác định chương trình 2020–2023 tiếp tục duy trì nhóm đọc sách tại hai trong số bốn xã thí điểm. Việc mở lớp kể chuyện tại năm xã khác cho thấy địa bàn hoạt động của chương trình đã được mở rộng, song chưa có tư liệu để xác định hai hình thức thử nghiệm còn lại có được kế thừa hay không.

**v6**

> Sự kế thừa giữa hai chương trình thể hiện ở việc chương trình giai đoạn 2020–2023 tiếp tục duy trì nhóm đọc sách tại hai trong số bốn xã từng tham gia thử nghiệm ba hình thức sinh hoạt văn hóa giai đoạn 2015–2018. Cùng với việc duy trì nhóm đọc sách, chương trình đã mở lớp kể chuyện tại năm xã khác, song đến nay chưa tìm được tư liệu cho biết hai hình thức thử nghiệm còn lại có được tiếp tục triển khai hay không.

### Độ giống văn phong chuẩn

**Phiếu 1** · v4 9 · v5 10 · v6 8

v5 lấy phạm vi tư liệu làm điểm tựa. v4 và v6 lặp “chương trình” ở đầu câu, riêng v6 chuyển sang kể “đã mở lớp” thay vì khái quát sự mở rộng địa bàn.

**Phiếu 2** · v4 10 · v5 9 · v6 8

v4 đi từ “Sự kế thừa” đến nhận xét “mở rộng địa bàn”. v6 lặp “duy trì nhóm đọc sách” rồi kể tiếp. v5 nêu giới hạn tư liệu ở cả đầu và cuối, nhịp hơi trùng.

### Chất lượng khoa học

**Phiếu 1** · v4 10 · v5 10 · v6 10

v4 và v5 rút ra “mở rộng địa bàn”, v6 nêu “năm xã khác”. Cả ba giới hạn phần kế thừa đã xác định ở nhóm đọc sách tại hai xã và để ngỏ hai hình thức còn lại.

**Phiếu 2** · v4 10 · v5 10 · v6 10

v6 nêu “năm xã khác”, v5 và v4 rút ra việc mở rộng địa bàn có căn cứ. Cả ba để ngỏ số phận hai hình thức còn lại.
