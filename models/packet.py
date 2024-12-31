from dataclasses import field
from typing import Optional

from .base import Model
from .rectangle import Rectangle
from .reset import Reset
from .route import Route
from .unit import Unit


class Packet(Model):
    units: list[Unit] = None  # 实体数组
    texts: list[str] = None   # 文本数组
    reset: Optional[Reset] = None  # 重置（初始化）
    message: Optional[str] = None  # 消息
    route: Optional[Route] = None  # 路径
    rectangle: Optional[Rectangle] = None  # 矩形
