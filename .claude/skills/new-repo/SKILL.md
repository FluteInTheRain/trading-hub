---
name: new-repo
description: Use when starting a new code repo for the Trading System Platform (matching-engine, market-data, paper-trading, backtesting, fix-gateway, risk-observability) - scaffolds it next to trading-hub with the personal GitHub identity, CI and CLAUDE.md pointing back to the hub.
---

# New Repo

Tạo repo code mới cho một project của nền tảng. Chỉ tạo khi tới lượt (xem `roadmap.md`), không tạo trước.

## Danh tính (rất quan trọng)

Máy này có git global là email công ty. Repo này là **cá nhân**:

- Trong repo: `git config user.name FluteInTheRain` và `git config user.email khangnl2000@gmail.com`.
- `gh` có hai tài khoản, tài khoản active thường là `khangnguyennhat` (không dùng). Chỉ dùng token cá nhân theo từng lệnh, không `gh auth switch`:
  `export GH_TOKEN=$(gh auth token --user FluteInTheRain)`, rồi kiểm `gh api user -q .login` phải ra `FluteInTheRain`.
- SSH chưa có key cho tài khoản cá nhân: dùng remote HTTPS `https://github.com/FluteInTheRain/<repo>.git` và push bằng
  `git -c credential.helper= -c "credential.helper=!gh auth git-credential" push -u origin main`.
- Repo để **public** (Khang đã chốt). Không đưa thông tin công ty vào.
- Tạo repo GitHub và push là hành động ra ngoài: xác nhận tên repo với Khang trước khi tạo.

## Các bước

1. Vị trí: `~/Downloads/trading/<repo>/` (cạnh `trading-hub`). `git init -b main`, đặt danh tính ở trên **trước** commit đầu.
2. Go: `go mod init github.com/FluteInTheRain/<repo>`. Cấu trúc: `cmd/`, `internal/`, `Makefile` (`test`, `lint`, `run`, `bench`), `.gitignore`. Python (backtesting): `pyproject.toml`, venv riêng, `tests/`.
3. CI `.github/workflows/ci.yml`: Go chạy `go vet ./...` và `go test -race ./...`; Python chạy `pytest`.
4. `CLAUDE.md` ngắn: mục tiêu repo, link spec và ADR trong hub (`../trading-hub/specs/NN-*.md`, `../trading-hub/adr/`), quy ước code, nhắc dùng `claude --add-dir ../trading-hub`.
5. `README.md` ngắn: repo làm gì, chạy thế nào, link về hub.
6. Sao chép từ hub: `.github/pull_request_template.md`, `.github/ISSUE_TEMPLATE/task.md`; thêm `.github/dependabot.yml` (ecosystem `gomod` hoặc `pip`, cộng `github-actions`, lịch `monthly`).
7. Commit đầu `chore: scaffold`, tạo repo GitHub public, push (xem mục Danh tính).
8. Bật cài đặt GitHub (tất cả miễn phí với repo public; dùng `GH_TOKEN` cá nhân):
   - Secret scanning + push protection: `gh api -X PATCH repos/FluteInTheRain/<repo> --input -` với `{"security_and_analysis":{"secret_scanning":{"status":"enabled"},"secret_scanning_push_protection":{"status":"enabled"}}}`.
   - CodeQL (default setup, không cần file workflow): `gh api -X PATCH repos/FluteInTheRain/<repo>/code-scanning/default-setup -f state=configured -f 'languages[]=go'` (hoặc `python`). Cần đã có code đúng ngôn ngữ.
   - Dependabot security updates: `gh api -X PUT repos/FluteInTheRain/<repo>/automated-security-fixes`.
   - Ruleset cho `main` **sau khi CI chạy xanh ít nhất một lần** (để biết tên check): bắt PR + check CI phải qua, chặn force-push và xóa nhánh, cho admin bypass (`bypass_actors`: `actor_type: RepositoryRole`, `actor_id: 5`, `bypass_mode: always`), qua `gh api -X POST repos/FluteInTheRain/<repo>/rulesets`. Hỏi Khang trước khi áp.
   - Liên kết Project: `gh project link 1 --owner FluteInTheRain --repo FluteInTheRain/<repo>` (cần scope `project` của token cá nhân).
9. Cập nhật bản đồ trong hub `README.md` rồi commit hub theo skill `hub-sync`. Tiến độ làm việc theo dõi ở GitHub Project "Trading Platform", không trong file.

Không dùng Claude Code GitHub Action (cần API key trả phí). Chỉ dùng tính năng miễn phí.

Không thêm thứ chưa cần: Docker, broker, DB, proto chỉ vào đúng milestone cần đến chúng.
