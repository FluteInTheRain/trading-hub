# trading-hub: hướng dẫn cho AI

Repo tài liệu của dự án học tập Trading System Platform (cá nhân, public). Không chứa code chạy.
Bản đồ repo, thứ tự đọc: `README.md`. Thứ tự làm: `roadmap.md`.

## Luôn nhớ

- Danh tính git/GitHub là **cá nhân** (`FluteInTheRain`, `khangnl2000@gmail.com`), không phải email công ty. Chi tiết và cách push: skill `new-repo`.
- Repo public: không ghi thông tin công ty, token, bí mật.
- Khang học để hiểu: dùng skill `trading-mentor` (Khang tự implement, AI hướng dẫn, không đưa cả file code).
- Quyết định có phương án thay thế thì ghi ADR (skill `adr`). Đọc `adr/` trước khi đề xuất thiết kế để không đề xuất lại phương án đã loại.
- Xong milestone thì đồng bộ hub (skill `hub-sync`).
- Không overengineering, không microservice sớm, tạo repo mới chỉ khi tới lượt.

## Skills của dự án (`.claude/skills/`)

| Skill | Dùng khi |
|---|---|
| `trading-mentor` | làm việc với bất kỳ project nào trong nền tảng |
| `adr` | chốt quyết định kỹ thuật có phương án thay thế |
| `new-repo` | dựng repo code mới |
| `hub-sync` | xong milestone, cập nhật GitHub Project, nhật ký |

Khi làm trong repo code, chạy `claude --add-dir ../trading-hub` để các skill và CLAUDE.md này được nạp.

## Skills chung (đã có sẵn trên máy, dùng kèm)

`superpowers:test-driven-development`, `superpowers:systematic-debugging`, `superpowers:requesting-code-review`, `pr-review-toolkit:*`, `design-doc-mermaid` (sơ đồ), `kb` (kho tri thức cá nhân).
