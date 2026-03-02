from lex_helper import SessionAttributes
from pydantic import ConfigDict, Field


class CustomSessionAttributes(SessionAttributes):
    model_config = ConfigDict(extra="allow")
    custom_field_1: str = Field(default="default_value")
    custom_field_2: int = Field(default=0)
    current_weather: str = Field(default="sunny")
