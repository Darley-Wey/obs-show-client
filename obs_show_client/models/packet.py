from pydantic import Field

from .base import Model
from .rectangle import Rectangle
from .reset import Reset
from .route import Route
from .unit import Unit


class Packet(Model):
    units: list[Unit] = Field(None, description="实体数组")
    texts: list[str] = Field(None, description="文本数组")
    reset: Reset = Field(None, description="重置（初始化）")
    message: str = Field(None, description="消息")
    route: Route = Field(None, description="路径")
    rectangle: Rectangle = Field(None, description="矩形")
