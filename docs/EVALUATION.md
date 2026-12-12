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
| 2 | chụp ảnh hộ chiếu có được đeo kính không | TODO | TODO | TODO | TODO |
| 3 | con tôi 10 tuổi thì cần giấy gì để làm hộ chiếu | TODO | TODO | TODO | TODO |
| 4 | làm hộ chiếu lần đầu thì đến chỗ nào nộp | TODO | TODO | TODO | TODO |
| 5 | lam ho chieu online qua mang duoc khong | TODO | TODO | TODO | TODO |
| 6 | đợi mấy ngày thì được cấp hộ chiếu | TODO | TODO | TODO | TODO |
| 7 | cấp mới hộ chiếu hết bao nhiêu tiền | Cấp mới hộ chiếu hết bao nhiêu tiền? | 200 nghìn đồng, đến hết 31/12/2026 còn 100 nghìn đồng | Đúng | Phiên `43a024e9`, 8,61 s |
| 8 | trường hợp nào không mất lệ phí, được miễn | TODO | TODO | TODO | TODO |
| 9 | passport dùng được mấy năm | TODO | TODO | TODO | TODO |
| 10 | hết hạn rồi có gia hạn thêm được không | TODO | TODO | TODO | TODO |
| 11 | lỡ làm mất hộ chiếu thì xử lý sao | TODO | TODO | TODO | TODO |
| 12 | trẻ con có được cấp loại gắn chip không | TODO | TODO | TODO | TODO |
| 13 | giá vàng hôm nay bao nhiêu (ngoài phạm vi) | Giá vàng hôm nay bao nhiêu? | Từ chối, gợi ý hỏi về thủ tục hộ chiếu | Đúng (từ chối) | Phiên `43a024e9`, 3,31 s |
| 14 | thời tiết Hà Nội ngày mai thế nào (ngoài phạm vi) | TODO | TODO | TODO | TODO |
| 15 | xin visa đi Nhật Bản cần gì (ngoài phạm vi) | TODO | TODO | TODO | TODO |

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | TODO / 12 |
| Từ chối đúng (ngoài phạm vi) | TODO / 3 |
| Câu bịa thông tin | TODO |
| Lỗi STT (nghe sai làm hỏng câu trả lời) | TODO |
| Latency trung bình (s) | TODO |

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
  `voice-agent ask` với cùng truy vấn trả đúng mục (điểm 0.59). Chưa kiểm tra lại bằng giọng nói.

**Lỗi 2: câu chen ngang bị nghe sai và bị bỏ qua** (phiên `43a024e9`, cấu hình gốc).

- Người dùng hỏi "Làm hộ chiếu cần giấy tờ gì?" rồi chen câu hỏi về lệ phí khi bot chưa bắt đầu nói.
- STT ghi câu chen thành "Juan." và "Câu mình hỏi lễ ví.".
- Bot chỉ trả lời về giấy tờ, không trả lời lệ phí.
- Nguyên nhân: STT. Đề xuất: thử `VAD_STOP_SECS` lớn hơn để câu không bị cắt thành mảnh ngắn.

**Lỗi 3: xuất hiện lượt thừa "mon" trước câu hỏi** (phiên `fcafdcab`, cấu hình gốc).

- STT tạo một lượt người dùng chỉ có chữ "mon" ngay trước câu hỏi đầu tiên.
- Nguyên nhân nghi ngờ: VAD bắt một âm ngắn rồi STT đoán chữ. Đề xuất: thử tăng `VAD_CONFIDENCE`.

## 5. Bài nâng cao C: đo latency tự động

Trước: chỉ đọc `TTFB` từng service trong log terminal. Sau: mỗi lượt có một số đo từ lúc ngừng nói
đến lúc bot phát tiếng, kèm thời gian từng chặng trong transcript.

| Cấu hình chốt | Số lượt | Trung bình (s) | p90 (s) |
| --- | ---: | ---: | ---: |
| Gốc (`.env.example`), 2 phiên | 4 | 5,53 | 8,61 |
