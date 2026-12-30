# [TM Photo](https://thanhmai3883.github.io/tm-photo/)

Bản chỉnh ảnh độc lập trên GitHub Pages, dựa trên [photobaer 0.7.0](https://github.com/IT-BAER/photobaer/tree/766e90cf63a952cf50f396b433e384f45ba5eb36), © 2026 IT-BAER. AGPL-3.0-only.

## Build
Download the [original source](https://thanhmai3883.github.io/tm-photo/upstream.zip) as upstream.zip and the [official release](https://github.com/IT-BAER/photobaer/releases/download/v0.7.0/photobaer-v0.7.0.zip) as release.zip. Run python3 build.py, then serve public over HTTPS. See .github/workflows/pages.yml for all commands. The upstream source contains its own Rust and pnpm build instructions. All modifications are in build.py (name, icons, links and service worker cache scope, 2026-12-31).

## Kéo thả ảnh
Khi mở PSD, thả ảnh PNG, JPG hoặc WebP từ máy vào vùng vẽ hoặc Layers để chèn Smart Object. Mỗi tệp một layer. Thả lên thanh tab để mở riêng. Ctrl+Z hoàn tác từng lần chèn.
