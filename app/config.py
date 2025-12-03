from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db: str
    user: str
    db_password: str
    host: str
    port: int
    db_name: str

    @property
    def db_url(self):
        return f"{self.db}://{self.user}:{self.db_password}@{self.host}:{self.port}/{self.db_name}"

    class Config():
        env_file = ".env"



settings = Settings()
