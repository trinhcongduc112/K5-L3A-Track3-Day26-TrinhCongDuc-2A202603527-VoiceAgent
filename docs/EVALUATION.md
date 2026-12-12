# Đánh giá end-to-end

Hỏi bằng **giọng nói** toàn bộ câu trong `eval/questions.json` (cấu hình chốt trong
`ARCHITECTURE.md`). Lấy câu STT nghe được và câu bot trả lời từ `logs/transcript-*.jsonl`.

> 👀 Xem bài mẫu đã điền đầy đủ, có sơ đồ và biểu đồ: [`EVALUATION.example.md`](examples/EVALUATION.example.md)

## 1. Retrieval offline

Dán kết quả dòng cuối của `voice-agent eval`:

```text
Retrieval accuracy: 100% (22/22)
```

Lần chạy đầu đạt 82% (18/22). Đã sửa tiêu đề 4 mục trong `faq.md` cho gần cách nói của người dùng.
Vì sửa theo chính bộ câu này, con số 100% không đại diện cho câu hỏi mới.

## 2. Kết quả bằng giọng nói

| # | Câu hỏi (nói) | STT nghe được | Bot trả lời (tóm tắt) | Đúng tài liệu? | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| 1 | muốn làm passport thì phải chuẩn bị giấy tờ gì | TODO | TODO | TODO | TODO |
| 2 | điền tờ khai mẫu nào vậy | TODO | TODO | TODO | TODO |
| 3 | chụp ảnh hộ chiếu có được đeo kính không | TODO | TODO | TODO | TODO |
| 4 | con tôi 10 tuổi thì cần giấy gì để làm hộ chiếu | TODO | TODO | TODO | TODO |
| 5 | làm hộ chiếu lần đầu thì đến chỗ nào nộp | TODO | TODO | TODO | TODO |
| 6 | lam ho chieu online qua mang duoc khong | TODO | TODO | TODO | TODO |
| 7 | thứ bảy có nhận hồ sơ không | TODO | TODO | TODO | TODO |
| 8 | đợi mấy ngày thì được cấp hộ chiếu | TODO | TODO | TODO | TODO |
| 9 | cấp mới hộ chiếu hết bao nhiêu tiền | TODO | TODO | TODO | TODO |
| 10 | hộ chiếu bị hỏng cấp lại tốn bao nhiêu | TODO | TODO | TODO | TODO |
| 11 | trường hợp nào không mất lệ phí, được miễn | TODO | TODO | TODO | TODO |
| 12 | gửi hộ chiếu về nhà qua bưu điện được chứ | TODO | TODO | TODO | TODO |
| 13 | passport dùng được mấy năm | TODO | TODO | TODO | TODO |
| 14 | hết hạn rồi có gia hạn thêm được không | TODO | TODO | TODO | TODO |
| 15 | lỡ làm mất hộ chiếu thì xử lý sao | TODO | TODO | TODO | TODO |
| 16 | trẻ con có được cấp loại gắn chip không | TODO | TODO | TODO | TODO |
| 17 | làm hộ chiếu có bị lấy dấu vân tay không | TODO | TODO | TODO | TODO |
| 18 | giá vàng hôm nay bao nhiêu (ngoài phạm vi) | TODO | TODO | TODO | TODO |
| 19 | thời tiết Hà Nội ngày mai thế nào (ngoài phạm vi) | TODO | TODO | TODO | TODO |
| 20 | xin visa đi Nhật Bản cần gì (ngoài phạm vi) | TODO | TODO | TODO | TODO |
| 21 | đăng ký kết hôn ở phường nào (ngoài phạm vi) | TODO | TODO | TODO | TODO |
| 22 | học phí ngành công nghệ thông tin (ngoài phạm vi) | TODO | TODO | TODO | TODO |

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | TODO / 17 |
| Từ chối đúng (ngoài phạm vi) | TODO / 5 |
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

**Lỗi 2 và 3:** TODO

## 5. Bài nâng cao C: đo latency tự động

Trước: chỉ đọc `TTFB` từng service trong log terminal. Sau: mỗi lượt có một số đo từ lúc ngừng nói
đến lúc bot phát tiếng, kèm thời gian từng chặng trong transcript.

| Cấu hình chốt | Số lượt | Trung bình (s) | p90 (s) |
| --- | ---: | ---: | ---: |
| TODO | TODO | TODO | TODO |
