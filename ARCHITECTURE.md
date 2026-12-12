# Voice Agent Architecture Record

Team cập nhật tài liệu này cùng source. Ghi quyết định kiểm chứng được (số liệu, file, lệnh),
không ghi API key. `voice-agent submission-check` fail nếu còn chữ `TODO`.

> 👀 Xem bài mẫu đã điền đầy đủ, có sơ đồ và biểu đồ: [`ARCHITECTURE.example.md`](docs/examples/ARCHITECTURE.example.md)

## 1. System overview

Mô tả luồng từ âm thanh người dùng đến âm thanh trả lời, gồm transport, VAD, STT, LLM, tool,
TTS và nơi ghi transcript. Sửa sơ đồ nếu bạn thay đổi pipeline.

```text
Mic ─► WebRTC ─► VAD ─► STT ─► LLM ◄──► search_knowledge
                                │
Loa ◄── WebRTC ◄──────── TTS ◄──┘

Ghi log: STT, LLM, latency observer ─► logs/transcript-<session>.jsonl
```

- **Domain:** thủ tục cấp hộ chiếu phổ thông ở trong nước.
- **Người dùng mục tiêu:** công dân Việt Nam chuẩn bị làm, đổi hoặc cấp lại hộ chiếu.
- **Phạm vi trả lời:** giấy tờ, ảnh, nơi nộp, nộp trực tuyến, thời gian giải quyết, lệ phí và miễn
  lệ phí, nhận kết quả, thời hạn hộ chiếu, mất hộ chiếu, hộ chiếu gắn chip.
- **Ngoài phạm vi:** visa, căn cước, hộ tịch và mọi chủ đề khác. Các trường hợp bị từ chối cấp
  hộ chiếu cũng để ngoài, vì chưa kiểm chứng được nội dung điều luật.

Luồng một lượt: trình duyệt gửi âm thanh qua SmallWebRTC, Silero VAD và smart-turn của Pipecat
xác định người dùng nói xong, STT chuyển thành chữ, LLM gọi `search_knowledge`, rồi TTS đọc câu
trả lời. `UserBotLatencyObserver` của Pipecat đo độ trễ từng lượt và
[`latency.py`](src/voice_agent/latency.py) ghi vào transcript.

## 2. Thành phần và cấu hình chốt

| Thành phần | Provider / model | Tham số chính | Lý do chọn |
| --- | --- | --- | --- |
| STT | OpenAI `gpt-4o-transcribe` | `language=vi` | Hỗ trợ tiếng Việt, dùng chung một API key |
| LLM | OpenAI `gpt-4.1-mini` | `temperature=0.3`, `max_tokens=300` | Model nhỏ, có function calling; nhiệt độ thấp để bám tài liệu |
| TTS | OpenAI `gpt-realtime-2.1-mini` | giọng `marin`, `speed=1.0`, đọc tiếng Việt giọng ấm | Streaming, dùng chung API key |
| VAD / turn-taking | Silero VAD + smart-turn | `stop_secs=0.2`, `confidence=0.7`, cho ngắt lời | Giá trị Pipecat khuyến nghị; so sánh ở mục 4 |
| Knowledge base | 19 mục, nguồn ghi đầu [`faq.md`](knowledge/faq.md) | `KB_TOP_K=3`, `KB_MIN_SCORE=0.2` | Trang Công an cấp tỉnh và LuatVietnam, tra cứu 12/12/2026 |

## 3. Grounding và an toàn

- **System prompt** ([`prompts.py`](src/voice_agent/prompts.py)): trả lời bằng tiếng Việt, tối đa
  3 câu ngắn, không markdown, không bịa.
- **Gọi tool:** mọi câu hỏi kiến thức phải gọi `search_knowledge` trước. Chào hỏi, cảm ơn thì không.
- **`found=false`:** tool trả danh sách rỗng, bot nói "Xin lỗi, mình chưa có thông tin này trong
  tài liệu" và gợi ý hỏi chủ đề khác.
- **Giới hạn:** việc bám tài liệu dựa vào prompt và kết quả tool, không có bộ lọc sau khi LLM trả
  lời, nên vẫn phải kiểm tra bằng transcript.
- **Thông tin thời hạn:** câu trả lời về lệ phí nêu rõ mốc ngày, vì chính sách giảm và miễn có hạn.
- **Log:** chỉ ghi chữ của người dùng, bot và số đo latency. Không ghi audio, không ghi API key.
  `logs/` không được commit.

## 4. Thí nghiệm tuning

Đo latency = từ lúc ngừng nói đến lúc nghe tiếng đầu tiên của bot (bấm giờ hoặc đọc TTFB
trong log). Mỗi cấu hình hỏi cùng ≥ 5 câu.

| # | Thay đổi so với baseline | Latency TB (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | Baseline (`.env.example`) | 5,17 | 0 | 5 / 5 | 5 câu lấy từ 3 phiên; câu 2 hỏi sau khi sửa tài liệu; câu 4 không ngừng giữa chừng; số lần cắt lời đếm theo transcript |
| 1 | `VAD_STOP_SECS=0.6` | 5,61 | 0 | 4 / 5 | Câu mất hộ chiếu (STT nghe "Lỡ là mất...") bot chỉ nói lệ phí cấp lại, không nhắc trình báo |
| 2 | `VAD_STOP_SECS=1.0` | 5,05 | 0 | 5 / 5 | STT nghe "hộ chiếu" thành "rượu chiếu" nhưng bot vẫn đúng |

Latency là trung bình 5 câu, đo bằng `UserBotLatencyObserver` (phiên `60d93adc` cho 0.6, `84003336`
cho 1.0). Số lần bị cắt lời đếm theo transcript: không câu nào bị tách hay bị bot chen khi đang hỏi.

Kết luận cấu hình chốt và trade-off: giữ cấu hình gốc (`VAD_STOP_SECS=0.2`). Ba cấu hình chênh nhau
dưới 0,6 s, nhỏ hơn nhiều so với dao động giữa các lượt (khoảng 3,3 đến 8,6 s), và không cấu hình nào
bị cắt lời, nên chưa có cơ sở để đổi. Bộ đánh giá 15 câu cũng chạy ở cấu hình gốc. LLM và STT chiếm
phần lớn độ trễ nên là chỗ đáng tối ưu tiếp. Hạn chế: mỗi cấu hình chỉ 5 câu, chạy một lần.

## 5. Failure policy

| Tình huống | Hành vi mong muốn | Đã kiểm tra? |
| --- | --- | --- |
| Câu hỏi ngoài tài liệu | Từ chối lịch sự, gợi ý chủ đề khác | Có: "Giá vàng hôm nay?" bị từ chối (phiên `43a024e9`) |
| STT nghe sai / câu mơ hồ | Hỏi lại một câu ngắn | Có, chưa đạt: nghe "Trẻ con" thành "Chị Quân", bot không hỏi lại (phiên `98af5ffe`) |
| Người dùng ngắt lời | Bot dừng phát, nghe câu mới; transcript ghi `interrupted=true` | Có: bot dừng và trả lời câu mới về lệ phí (phiên `98af5ffe`) |
| Provider lỗi 401/429/timeout | Khởi động báo lỗi nếu thiếu key; lỗi lúc chạy chỉ hiện ở log, chưa có câu thoại dự phòng | Chưa thử lỗi lúc chạy |
| Người dùng im lặng lâu | Bot chờ, không tự hỏi lại (chưa xử lý idle) | Chưa thử riêng; code không có xử lý idle |

## 6. Reproducibility

- Python 3.12.3, `pipecat-ai` 1.18.0; model như bảng mục 2.
- Máy đo: Intel Core i5-12500H (16 luồng), 15 GiB RAM, Linux. Mạng: Wi-Fi.
- Chạy: `voice-agent run`, mở <http://localhost:7860/client>.
- Đổi cấu hình: `VAD_STOP_SECS=0.6 voice-agent run`.
- Độ trễ: `voice-agent latency logs/transcript-<session>.jsonl`, tính từ lúc ngừng nói đến lúc bot
  bắt đầu phát tiếng (không gồm câu chào).
