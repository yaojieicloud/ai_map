from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    # 登录口令（也是写接口 X-Auth-Token 兜底凭证）
    auth_token: str = ""
    # 高德服务端 Key（调路线/行政区接口，不下发浏览器）
    amap_web_key: str = ""
    # 高德 JS API Key（前端用，须配授权域名白名单）
    amap_js_key: str = ""
    amap_js_security: str = ""
    # 主用 LLM（OpenAI 兼容接口）
    llm_base_url: str = ""
    llm_api_key: str = ""
    llm_model: str = "qwen3.7-plus"
    # 兜底 LLM
    llm_fallback_base_url: str = ""
    llm_fallback_api_key: str = ""
    llm_fallback_model: str = "deepseek-v4-flash"

    port: int = 9000
    # SQLite 路径（默认 ./data/spots.db，容器内切 /app/data）
    db_path: str = ""
    # 旧库迁移源（可选；默认自动探测 ../data/spots.db 与 /opt/moto-map/data/spots.db）
    legacy_db_path: str = ""
    # 可选 CORS（前端独立开发时用，逗号分隔）
    cors_origins: str = ""


settings = Settings()
