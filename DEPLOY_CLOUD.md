# Hướng dẫn đưa IELTS Studio lên Cloud 24/7 Miễn phí (Link HTTPS công khai)

Ứng dụng **IELTS Studio** đã được đóng gói sẵn cho chế độ **đa người dùng công khai (`PUBLIC_MODE=1`)**:
- Mọi người có thể vào học miễn phí ngay **8 bài Ngữ pháp (72 câu)**, **80 thẻ Flashcard Active Recall**, **70 bài Thực hành nền** và **188 đề 4 kỹ năng**.
- Khi đăng ký tài khoản (tên đăng nhập + mật khẩu, mất 5 giây), mỗi học viên có **XP, 6 chặng, chuỗi ngày, Sổ tay, Bộ thẻ Ôn tập và lịch sử chấm bài hoàn toàn tách biệt**.
- **`GEMINI_API_KEY` được khóa chặt trên máy chủ Cloud**: người dùng thường không thể xem, không thể sửa, không thể đổi model; mỗi học viên thường giới hạn mặc định **15 lượt chấm AI/ngày** (tài khoản Admin của bạn không giới hạn).

---

## Cách 1 (Khuyên dùng — Miễn phí mạnh nhất): Hugging Face Spaces

> Ưu điểm: **Miễn phí 2 vCPU / 16 GB RAM**, không cần thẻ tín dụng, không tự ngủ sau 15 phút (chỉ ngủ sau 48 giờ không có ai vào), có link trực tiếp dạng `https://<ten-cua-ban>-ielts-studio.hf.space`.

1. Tạo tài khoản miễn phí tại https://huggingface.co/join
2. Vào https://huggingface.co/new-space:
   - **Space name:** `ielts-studio`
   - **SDK:** chọn **Docker** → chọn template **Blank**
   - **Hardware:** `CPU basic · 2 vCPU · 16 GB · FREE`
   - **Visibility:** `Public` → bấm **Create Space**
3. Mở tab **Settings → Variables and secrets → New secret**, thêm 3 bí mật sau:
   - `GEMINI_API_KEY` = *(dán API Key Gemini của bạn)*
   - `ADMIN_PASSWORD` = *(đặt mật khẩu mạnh cho tài khoản `admin` của bạn)*
   - `SESSION_SECRET` = *(gõ 1 chuỗi ký tự ngẫu nhiên dài khoảng 32 ký tự)*
   - *(Tuỳ chọn)* thêm Variable `AI_DAILY_LIMIT` = `15` (số lượt AI miễn phí/ngày cho mỗi học viên).
4. Đẩy thư mục dự án lên Space (mở PowerShell tại thư mục dự án):
   ```powershell
   git remote add hf https://huggingface.co/spaces/<TEN_USER_HF>/ielts-studio
   git push hf main
   ```
   *(Lưu ý: `.gitignore` đã chặn sẵn `.env` và `data/`, nên API Key cá nhân trên máy tính tuyệt đối không bị đẩy lên!)*
5. Chờ ~2 phút Space build xong → bấm nút **App** hoặc mở trực tiếp link `https://<ten-user-hf>-ielts-studio.hf.space` từ bất kỳ điện thoại hay máy tính nào!

---

## Cách 2: Render.com (Tự động deploy từ GitHub)

> Ưu điểm: Miễn phí không cần thẻ tín dụng, tự động nhận cấu hình từ file `render.yaml`, có link dạng `https://ielts-studio.onrender.com`.

1. Tạo 1 repository mới trên https://github.com/new (đặt tên `ielts-studio`).
2. Đẩy code từ thư mục dự án lên GitHub:
   ```powershell
   git remote add origin https://github.com/<TEN_GITHUB>/ielts-studio.git
   git push -u origin main
   ```
3. Đăng nhập https://render.com bằng GitHub → chọn **New + → Blueprint** → chọn repo `ielts-studio`.
4. Render sẽ tự đọc `render.yaml` và hỏi bạn điền 2 biến bí mật:
   - `GEMINI_API_KEY`
   - `ADMIN_PASSWORD`
5. Bấm **Apply** → chờ ~3 phút là có link HTTPS công khai chạy 24/7!

---

## Lưu ý về dữ liệu khi chạy Cloud miễn phí
- Gói miễn phí của Render / Hugging Face Spaces sẽ **làm mới ổ đĩa tạm** mỗi khi bạn deploy lại code hoặc container khởi động lại sau khi ngủ.
- Nếu sau này web có nhiều người dùng thật và bạn muốn **lưu vĩnh viễn không bao giờ mất dữ liệu tài khoản**, chỉ cần bật **Persistent Storage** (trên Hugging Face Spaces chỉ $5/tháng, gắn `DATA_DIR=/data`) hoặc chuyển database sang PostgreSQL miễn phí (Supabase/Neon).
