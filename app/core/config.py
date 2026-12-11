import os
from dataclasses import dataclass
from functools import lru_cache

DEFAULT_DATABASE_URL = "postgresql+asyncpg://lighter:lighter@127.0.0.1:5432/lighter_perps"

@dataclass(frozen=True)
class Settings:
    database_url: str

@lru_cache
def get_settings() -> Settings:
    return Settings(database_url = os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL))