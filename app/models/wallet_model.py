from pydantic import BaseModel, Field, ConfigDict


class GenerateRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    count: int = Field(
        default = 1,
        ge = 1,
        le = 100,
    )
    add_prefix: bool = Field(
        default = True,
    )

class Wallet(BaseModel):
    address: str
    private_key: str

