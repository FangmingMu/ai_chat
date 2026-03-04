# Design: 动态配置页面设计

## Configuration Flow
1. **Init**: 
   - 检查 `page.client_storage.get("api_key")` 等。
   - 若不存在，读取 `os.getenv`。
   - 若仍不存在，留空。
2. **Update**:
   - 用户打开 Dialog，填充当前生效的配置。
   - 点击“保存”，更新 `client_storage` 并同步到内存变量。
   - 重新实例化或更新 `AsyncOpenAI` 对象。

## UI Components
- **Settings Dialog**:
    - `TextField` (label="API Base URL", password=False)
    - `TextField` (label="API Key", password=True)
    - `TextField` (label="Model ID")
    - `ElevatedButton` (text="保存")

## Persistence
Flet 的 `page.client_storage` 会将数据保存在本地特定目录（Windows 下通常在 `%APPDATA%`），适合存放此类配置。
