"""

references:
https://fastapi.tiangolo.com/advanced/settings/#reading-a-env-file
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "NFJ Membership API"
    admin_email: str | None = None
    secret_key: str

    #model_config = SettingsConfigDict(env_file=".env", env_prefix="NFJ_MEMBERSHIP_API_")
    model_config = SettingsConfigDict(env_prefix="NFJ_MEMBERSHIP_API_")
