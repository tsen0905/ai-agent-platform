# AI Agent 任務管理平台

這是一個基於 Python FastAPI 與 MongoDB 建構的後端系統，專為管理 AI Agent 任務而設計。本專案強調安全性、模組化架構以及容器化部署，並內建完整的角色權限控管（RBAC）。

## 功能特色

- **身分驗證 (Authentication)**: 使用 JWT (JSON Web Token) 進行標準化驗證，並使用 bcrypt 進行密碼加密儲存。
- **角色權限控管 (RBAC)**: 嚴格區分 `user` (一般使用者) 與 `admin` (管理員) 權限。
- **AI Agent 整合**: 包含 "Antigravity" Agent 框架介面，支援背景非同步執行使用者提交的 Prompt。
- **安全防護**: 實作 Rate Limiting (請求限流) 防止濫用，並具備輸入資料驗證機制。
- **稽核與紀錄**: 完整記錄任務執行狀態、時間與結果。
- **基礎設施**: 提供 Dockerfile 與 docker-compose.yml，支援一鍵快速部署。
- **CI/CD**: 整合 GitHub Actions 進行自動化測試，並包含 CodeQL 程式碼弱點掃描。

## 專案結構

```
ai_agent_platform/
├── app/
│   ├── api/            # API 路由與相依性注入 (Dependencies)
│   ├── core/           # 核心設定、安全性、日誌、例外處理
│   ├── db/             # 資料庫連線 (使用 Beanie/MongoDB)
│   ├── models/         # 資料庫模型定義
│   ├── schemas/        # Pydantic 資料驗證與序列化模型
│   ├── services/       # 業務邏輯層
│   ├── antigravity_agent/ # AI Agent 執行引擎介面
│   └── main.py         # 應用程式進入點
├── requirements.txt    # Python 套件依賴清單
├── Dockerfile          # 應用程式容器設定
├── docker-compose.yml  # 服務編排設定 (App + MongoDB)
└── .env.example        # 環境變數範例檔
```

## 安裝與執行

### 前置需求

- Docker 與 Docker Compose

### 步驟

1. **複製專案**

2. **環境設定**
   複製範例環境變數檔：
   ```bash
   cp .env.example .env
   ```
   請編輯 `.env` 檔案，設定您的 `SECRET_KEY` 與其他敏感資訊。

3. **使用 Docker Compose 啟動**
   ```bash
   docker-compose up --build
   ```
   此指令將會啟動 FastAPI 後端服務 (Port 8000) 以及 MongoDB 資料庫 (Port 27017)。

4. **存取 API**
   - OpenAPI 文件: http://localhost:8000/api/v1/docs (或查看 http://localhost:8000/docs)

## API 使用範例

### 1. 註冊使用者 (Register)
`POST /api/v1/auth/register`
```json
{
  "email": "user@example.com",
  "password": "password123",
  "full_name": "測試使用者"
}
```

### 2. 登入 (Login)
`POST /api/v1/auth/login`
(Form Data: `username=user@example.com`, `password=password123`)
回傳: `access_token`

### 3. 提交任務 (Submit Task)
`POST /api/v1/tasks/`
標頭 (Headers): `Authorization: Bearer <token>`
```json
{
  "prompt": "請分析這筆資料..."
}
```

### 4. 管理員查看任務列表 (Admin List Tasks)
`GET /api/v1/tasks/` (需具備 Admin 權限)

## 開發說明

- 程式語言: Python 3.11
- 框架: FastAPI
- 資料庫: MongoDB (使用 Beanie ODM)

### 本地執行 (不使用 Docker)
1. 安裝相依套件: `pip install -r requirements.txt`
2. 確保本地已啟動 MongoDB。
3. 啟動應用程式: `uvicorn app.main:app --reload`
