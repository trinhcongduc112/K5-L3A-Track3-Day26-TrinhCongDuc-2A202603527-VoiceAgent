# Báo cáo nộp bài

## Người nộp

- Họ tên và MSSV: Trịnh Công Đức, 2A202603527
- Lớp: L3A
- Domain đã chọn: thủ tục cấp hộ chiếu phổ thông ở trong nước

## Video demo

Dài 1–2 phút, có đủ: một câu trả lời đúng, một câu ngoài phạm vi bị từ chối, một lần ngắt lời bot.
Đặt quyền *Bất kỳ ai có đường liên kết đều xem được*.

Link video: https://drive.google.com/file/d/15DVHzy1NVR8aLRjHFYGwObO-oGHG69BW/view

## Khai báo sử dụng AI

| Công cụ | Dùng cho phần nào |
| --- | --- |
| Claude Code (Claude, Anthropic) | Chọn domain; soạn `knowledge/faq.md` từ các nguồn ghi trong file; viết `eval/questions.json` |
| Claude Code | Code đo latency (`src/voice_agent/latency.py`, `tests/test_latency.py`) |
| Claude Code | Soạn phần mô tả trong `ARCHITECTURE.md` và khung `docs/EVALUATION.md`; viết phân tích lỗi và điền kết quả từ transcript giọng nói của người nộp |

Không dùng AI thì ghi "Không sử dụng".
