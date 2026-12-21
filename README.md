# Cashew + Nói để ghi

Bản Cashew (https://github.com/jameskokoska/cashew, GPL-3) có thêm nút micro để nói chi tiêu và lịch hẹn bằng tiếng Việt.

- `patches/cashew-voice.patch`: toàn bộ thay đổi so với Cashew commit 9cfbe50c.
- Mỗi lần đẩy bản vá mới, GitHub Actions (macOS 26) tự build file IPA chưa ký, đăng lên Releases và cập nhật `altstore.json`.
- Thêm nguồn vào AltStore: `https://raw.githubusercontent.com/<chủ>/cashew-voice/main/altstore.json`, rồi bấm Update trong AltStore.
