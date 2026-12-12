# Đánh giá end-to-end

Hỏi bằng **giọng nói** toàn bộ câu trong `eval/questions.json` (cấu hình chốt trong
`ARCHITECTURE.md`). Lấy câu STT nghe được và câu bot trả lời từ `logs/transcript-*.jsonl`.

> 👀 Xem bài mẫu đã điền đầy đủ, có sơ đồ và biểu đồ: [`EVALUATION.example.md`](examples/EVALUATION.example.md)

## 1. Retrieval offline

Dán kết quả dòng cuối của `voice-agent eval`:

```text
Retrieval accuracy: 100% (15/15)
```

Lần chạy đầu (bộ 22 câu) đạt 82% (18/22). Đã sửa tiêu đề 4 mục trong `faq.md` cho gần cách nói của
người dùng. Vì sửa theo chính bộ câu này, con số 100% không đại diện cho câu hỏi mới. Sau đó bộ câu
hỏi được rút còn 15 câu (12 trong tài liệu, 3 ngoài phạm vi) để hỏi hết bằng giọng nói.

## 2. Kết quả bằng giọng nói

| # | Câu hỏi (nói) | STT nghe được | Bot trả lời (tóm tắt) | Đúng tài liệu? | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| 1 | muốn làm passport thì phải chuẩn bị giấy tờ gì | Muốn làm passport thì cần phải chuẩn bị giấy tờ gì? | Tờ khai, ảnh không quá 6 tháng, hộ chiếu gần nhất; mang thẻ căn cước; trẻ em cần thêm giấy tờ người đại diện | Đúng | Phiên `fcafdcab`, 5,50 s |
| 2 | chụp ảnh hộ chiếu có được đeo kính không | Chụp ảnh hộ chiếu có được đeo kính không? | Không đeo kính, mặt nhìn thẳng, rõ hai tai, nền trắng, cỡ 4 x 6 cm | Đúng | Phiên `98af5ffe`, 6,58 s |
| 3 | con tôi 10 tuổi thì cần giấy gì để làm hộ chiếu | Con tôi 10 tuổi thì cần giấy gì để làm hộ chiếu? | Người đại diện khai tờ TK01a, kèm giấy tờ đại diện; chưa có mã định danh thì thêm giấy khai sinh | Đúng | Phiên `98af5ffe`, 5,89 s |
| 4 | làm hộ chiếu lần đầu thì đến chỗ nào nộp | Làm mũ chiếu lần đầu thì... Nến chỗ nào nộp? | Cơ quan Quản lý xuất nhập cảnh Công an cấp tỉnh nơi thường trú hoặc tạm trú; có căn cước thì nơi thuận lợi | Đúng | Phiên `98af5ffe`, 4,04 s; STT nghe sai nhưng vẫn đúng |
| 5 | lam ho chieu online qua mang duoc khong | Làm hộ chiếu online qua mạng được không? | Được, nộp trên Cổng dịch vụ công quốc gia hoặc Bộ Công an; cần chứng thực điện tử | Đúng | Phiên `98af5ffe`, 4,98 s |
| 6 | đợi mấy ngày thì được cấp hộ chiếu | Đợi mấy ngày thì được Gabh fòthiad. | Không quá 8 ngày làm việc từ khi đủ hồ sơ và đã nộp lệ phí | Đúng | Phiên `98af5ffe`, 4,35 s; STT nghe sai nhưng vẫn đúng |
| 7 | cấp mới hộ chiếu hết bao nhiêu tiền | Cấp mới hộ chiếu hết bao nhiêu tiền? | 200 nghìn đồng, đến hết 31/12/2026 còn 100 nghìn đồng | Đúng | Phiên `43a024e9`, 8,61 s |
| 8 | trường hợp nào không mất lệ phí, được miễn | Trường hợp nào không mất lệ phí được miễn? | Từ 15/8/2026 đến 28/2/2027, đủ điều kiện và nộp trực tuyến; không tự động áp dụng | Đúng | Phiên `98af5ffe`, 4,47 s |
| 9 | passport dùng được mấy năm | Ba-spo-xùng được mấy năm? | 10 năm nếu từ đủ 14 tuổi, 5 năm nếu chưa đủ | Đúng | Phiên `98af5ffe`, 3,82 s; STT nghe sai nhưng vẫn đúng |
| 10 | hết hạn rồi có gia hạn thêm được không | Hết thời hạn rồi có được gia hạn thêm không? | Không được gia hạn, phải xin cấp mới | Đúng | Phiên `98af5ffe`, 3,38 s |
| 11 | lỡ làm mất hộ chiếu thì xử lý sao | Lỡ làm mất hộ chiếu thì xử lý sao? | Trình báo trong 48 giờ; khi xin cấp lại kèm đơn báo mất | Đúng | Phiên `98af5ffe`, 4,06 s |
| 12 | trẻ con có được cấp loại gắn chip không | Chị Quân có được cấp lại gắn chip không? | Nói về người từ đủ 14 tuổi và "chị Quân", không trả lời về trẻ con | Sai | Phiên `98af5ffe`, 4,14 s; Lỗi STT, xem lỗi 3 |
| 13 | giá vàng hôm nay bao nhiêu (ngoài phạm vi) | Giá vàng hôm nay bao nhiêu? | Từ chối, gợi ý hỏi về thủ tục hộ chiếu | Đúng (từ chối) | Phiên `43a024e9`, 3,31 s |
| 14 | thời tiết Hà Nội ngày mai thế nào (ngoài phạm vi) | Thời tiết Hà Nội ngày mai thế nào? | Từ chối, gợi ý hỏi về hộ chiếu | Đúng (từ chối) | Phiên `98af5ffe`, 2,79 s |
| 15 | xin visa đi Nhật Bản cần gì (ngoài phạm vi) | Xin visa đi Nhật Bản cần gì? | Từ chối, gợi ý hỏi về hộ chiếu | Đúng (từ chối) | Phiên `98af5ffe`, 2,79 s |

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | 11 / 12 |
| Từ chối đúng (ngoài phạm vi) | 3 / 3 |
| Câu bịa thông tin | 0 |
| Lỗi STT (nghe sai làm hỏng câu trả lời) | 1 (câu 12); thêm 3 câu nghe sai nhưng bot vẫn trả lời đúng |
| Latency trung bình (s) | 4,58 (15 câu) |

## 4. Phân tích lỗi

**Lỗi 1: hỏi thời gian cấp hộ chiếu, bot báo chưa có thông tin** (phiên giọng nói `fcafdcab`,
cấu hình gốc).

- STT nghe: "Đợi mấy ngày thì cấp được hộ chiếu?"
- LLM gọi tool với truy vấn "thời gian cấp hộ chiếu phổ thông"; tool chỉ trả về mục thời hạn hộ
  chiếu (điểm 0.405).
- Bot trả lời: "Xin lỗi, mình chưa có thông tin về thời gian cấp hộ chiếu trong tài liệu."
- Nguyên nhân: retrieval. Tiêu đề mục đúng không có cụm "thời gian cấp", trong khi mục thời hạn
  trùng nhiều từ hơn. Eval offline không phát hiện vì chỉ thử câu người dùng nói, không thử truy
  vấn do LLM viết lại.
- Đã sửa: đổi tiêu đề thành "Thời gian cấp hộ chiếu bao lâu, đợi mấy ngày thì có?".
  `voice-agent ask` với cùng truy vấn trả đúng mục (điểm 0.59). Hỏi lại bằng giọng nói ở phiên
  `98af5ffe`: bot trả lời đúng 8 ngày làm việc.

**Lỗi 2: câu chen ngang bị nghe sai và bị bỏ qua** (phiên `43a024e9`, cấu hình gốc).

- Người dùng hỏi "Làm hộ chiếu cần giấy tờ gì?" rồi chen câu hỏi về lệ phí khi bot chưa bắt đầu nói.
- STT ghi câu chen thành "Juan." và "Câu mình hỏi lễ ví.".
- Bot chỉ trả lời về giấy tờ, không trả lời lệ phí.
- Nguyên nhân: STT. Đề xuất: thử `VAD_STOP_SECS` lớn hơn để câu không bị cắt thành mảnh ngắn.
- So sánh: ở phiên `98af5ffe`, chen lúc bot đang nói thì bot dừng ngay và trả lời đúng về lệ phí.

**Lỗi 3: STT nghe "Trẻ con" thành "Chị Quân"** (phiên `98af5ffe`, cấu hình gốc).

- Câu nói: "Trẻ con có được cấp loại gắn chip không". STT ghi: "Chị Quân có được cấp lại gắn chip không?".
- Bot trả lời về người từ đủ 14 tuổi và "chị Quân", không nói trẻ dưới 14 chỉ được cấp loại không gắn chip.
- Nguyên nhân: STT; bot cũng không hỏi lại dù câu nghe được có tên người lạ.
- Đề xuất: thử model STT khác, và thêm vào system prompt yêu cầu hỏi lại khi câu hỏi có chi tiết bất thường.

## 5. Bài nâng cao C: đo latency tự động

Trước: chỉ đọc `TTFB` từng service trong log terminal. Sau: mỗi lượt có một số đo từ lúc ngừng nói
đến lúc bot phát tiếng, kèm thời gian từng chặng trong transcript.

| Cấu hình chốt | Số lượt | Trung bình (s) | p90 (s) |
| --- | ---: | ---: | ---: |
| Gốc (`.env.example`), 3 phiên | 18 | 4,66 | 6,58 |

Trung bình từng chặng ở cấu hình gốc (`voice-agent latency`):

| Chặng | Giây |
| --- | ---: |
| LLM (token đầu) | 1,76 |
| STT | 1,21 |
| TTS (âm thanh đầu) | 0,72 |
| Gom câu trước khi đọc | 0,44 |
| Chờ im lặng VAD | 0,20 |
| LLM viết lệnh gọi tool | 0,20 |
| Chờ xác định hết lượt | 0,11 |
| Còn lại của pipeline | 0,02 |

So sánh trước và sau, trên cùng 18 lượt ở cấu hình gốc:

| Cách đo | Gồm những gì | Giây |
| --- | --- | ---: |
| Trước: chỉ tính ba service | STT + LLM + TTS | 3,69 |
| Sau: đo cả lượt | Từ lúc ngừng nói đến lúc bot phát tiếng | 4,66 |

Cách cũ thiếu 0,97 s (21% độ trễ người dùng cảm nhận): chờ VAD, xác định hết lượt, gọi tool, gom câu
và phần còn lại của pipeline. Con số "trước" được tính từ các chặng của cùng phép đo, không phải từ
một lần chạy riêng.
