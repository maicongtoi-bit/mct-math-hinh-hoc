# Hướng dẫn cho giáo viên

## Xem và in bài

1. Giải nén toàn bộ gói. Giữ `index.html`, `data.js`, `assets/` và `bai-01/` cùng cấp.
2. Mở `index.html`. Mặc định trang chỉ hiện bài đã đăng. Chọn **Tất cả** để xem 40 vị trí bài học.
3. Bấm tên hoặc hình của Bài 1 để mở riêng trang bài học. Trên thẻ Bài 1, cả bốn nút học liệu đều mở được trong cửa sổ xem nhanh. **Mở tab mới** đưa học sinh đến đúng mục đang chọn.
4. Trong **Đề bài**, bấm từng gợi ý khi cần. Có thể bật, tắt ký hiệu vuông góc tại F và hai đường tròn phụ. Để in đề, tắt đường phụ rồi chọn **In / Lưu PDF**.
5. Trong **Sơ đồ phân tích**, chọn câu a, b hoặc c, sau đó chọn **Tư duy ngược** hoặc **Chứng minh xuôi**. Dùng **Tiến**, **Lùi** hoặc **Tự chạy**.
6. Trong **Lời giải**, bấm tiêu đề từng câu để mở hoặc thu gọn. Dưới mỗi câu có nút mở thẳng video ở đoạn lời giải tương ứng. Bấm **Video lời giải** để xem đủ 10 mốc. Trên điện thoại, phóng to toàn màn hình và xoay ngang để đọc công thức.
7. Để in cả bài, chọn **Xem toàn bộ bài** rồi **Tất cả** ở phần sơ đồ và in. Bản in sẽ bỏ qua trình phát video.

## Hai lựa chọn về chất lượng video

Tệp `bai-01/video/bai_01_cinema_pro_web.mp4` đã được nén để tải nhẹ, giữ độ phân giải 1280 × 720, 30 hình/giây, âm thanh stereo và toàn bộ 10 mốc. Có thể dùng ngay.

Nếu muốn đăng đúng bản gốc, hãy giữ nguyên tệp nguồn `bai_01_cinema_pro_full.mp4` trên máy. Chép **một bản sao** vào thư mục `bai-01/video/` với tên `bai_01_cinema_pro_web.mp4` để thay bản nén. Giữ nguyên đường dẫn trong mã. Công cụ kiểm tra nhận diện cả hai bản qua SHA-256. Chỉ cần một MP4 trong kho.

## Kiểm tra trên máy

Mở thư mục đã giải nén trong Antigravity. Các lệnh dưới đây dùng Python 3.8 trở lên với thư viện chuẩn. Trên Windows có thể thay `python` bằng `py -3`, trên macOS hoặc Linux có thể dùng `python3`. Việc mở trực tiếp `index.html` không cần Python.

```sh
python tools/verify.py
python tools/verify.py --serve
```

Giữ cửa sổ lệnh thứ hai mở và truy cập [trang xem thử](http://127.0.0.1:8000/). Nếu cổng 8000 đang được dùng, chọn `--serve --port 8010`. Bấm Ctrl+C để dừng. Máy chủ xem thử chỉ phục vụ các tệp của trang chủ và Bài 1 trên máy hiện tại. Nếu thêm các bài khác, hãy cập nhật danh sách `RESOURCES` trong công cụ.

## Xuất bản trên GitHub Pages

- Với gói ZIP, mở `PROMPT_ANTIGRAVITY.txt` để xem quy trình tự động. Có thể làm thủ công theo các bước dưới đây.
- Chọn đúng tài khoản và kho dành cho website. Khi xuất bản công khai, học sinh và người ngoài đều có thể truy cập video, lời giải và dữ liệu bài. Hãy dùng bản chỉ có đề nếu cần giữ kín đáp án.
- Đưa tệp đã giải nén vào thư mục gốc của nhánh `main` đối với kho mới. Giữ `.nojekyll`, tên tệp, chữ hoa và chữ thường. Tệp `index.html` phải nằm ngay ở gốc nguồn xuất bản. Giữ tệp MP4 trong Git thông thường để trang phát trực tiếp.
- Trong kho, chọn **Settings → Pages → Build and deployment → Deploy from a branch → main → / (root) → Save**. Nếu kho đã có cấu hình khác, xem lại nguồn đang dùng để tránh ảnh hưởng trang hiện tại.
- Đợi GitHub báo xuất bản thành công. Mở địa chỉ chính xác mà Pages cung cấp. Giữ cả phần tên kho trong URL nếu có. Kiểm tra thẻ Bài 1, mở video, thử tua đến 02:39 và bấm **Đọc lời giải**.
- Thay `URL_TRANG_CHU` trong lệnh sau bằng địa chỉ trang chủ vừa nhận, có dấu `/` ở cuối.

```sh
python tools/verify.py --url "URL_TRANG_CHU"
```

Công cụ so sánh mã trang, dữ liệu, hình ảnh với bản trên máy và thử đọc 4 KiB đầu của video. Nếu nhận HTTP 206, công cụ còn kiểm tra tổng dung lượng của MP4. Nếu máy chủ trả 200 cho video, hãy thử tua thực tế. Khi trang báo 404, kiểm tra thư mục xuất bản, vị trí `index.html` và tiến trình triển khai.

## Cập nhật bài

- `data.js` lưu danh sách, tên bài, trạng thái và đường dẫn. Mục `video` trỏ tới MP4 từ trang chủ. Mục `trangVideo` trỏ tới trang có trình phát và mốc thời gian. Nếu chuyển sang một video độc lập ở bài khác, chỉ điền `video` và bỏ `trangVideo`.
- `bai-01/bai-01-data.json` chứa dữ liệu soạn thảo dạng LaTeX. Trang `bai-01/bai-01.html` có bản dữ liệu nhúng `LESSON_DATA` và công thức SVG dàn sẵn để mở ngoại tuyến. Đồng bộ cả hai bản khi sửa và dàn lại những công thức thay đổi. Mốc video nằm tại `video.moc`, tính theo giây.
- Nếu thay video, cập nhật thời lượng, đường dẫn, mốc, giá trị băm và các phép kiểm tra tương ứng trong `tools/verify.py`.
- Với Bài 2, dùng đúng mục `bai-02` đã có trong `data.js`. Cập nhật tên, tóm tắt, đường dẫn và trạng thái. Giữ mã bài duy nhất.

Tham khảo [cấu hình nguồn xuất bản GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) và [hướng dẫn tùy chỉnh dự án của Google Antigravity](https://antigravity.google/docs/customization-discovery/?tab=cli).
