from typing import Optional, Union
from pydantic import Field
from .base import Model


class Unit(Model):
    uid: Union[str, int]  # 单位唯一标识
    name: str = ''  # 单位名称
    position: tuple[float, float]  # 经纬度
    icon: str = "point"  # 图标
    side: str = "blue"  # 阵营与图标颜色，red/blue
    circle_size: float = Field(default=0)  # 圆形半径（米）
    course: float = 0  # 航向
    sector: Optional[tuple[float, float, float]] = None  # 扇形 [半径，起始角度，结束角度]
    target_line: Optional[tuple[float, float]] = None  # 目标线 [终点纬度，终点经度]

    @classmethod
    def create(cls) -> "Unit":
        """创建一个新的单位"""
        return cls(
            uid=-1,
            position=(0.0, 0.0),
        )

    def set_uid(self, value: Union[str, int]) -> "Unit":
        self.uid = value
        return self

    def set_name(self, value: str) -> "Unit":
        self.name = value
        return self

    def set_position(self, lat: float, lon: float) -> "Unit":
        self.position = (lat, lon)
        return self

    def set_icon(self, value: str) -> "Unit":
        self.icon = value
        return self

    def set_side(self, value: str) -> "Unit":
        self.side = value
        return self

    def set_circle_size(self, value: float) -> "Unit":
        self.circle_size = value
        return self

    def set_course(self, value: float) -> "Unit":
        self.course = value
        return self

    def set_sector(self, radius: float, start_angle: float, end_angle: float) -> "Unit":
        self.sector = (radius, start_angle, end_angle)
        return self

    def set_target_line(self, lat: float, lon: float) -> "Unit":
        self.target_line = (lat, lon)
        return self
