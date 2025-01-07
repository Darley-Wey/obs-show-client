from pydantic import Field

from .base import Model


class Rectangle(Model):
    ld: tuple[float, float] = Field(description="左下角经纬度")
    ru: tuple[float, float] = Field(description="右上角经纬度")
    color: str = Field("red", description="颜色")

    @classmethod
    def create(cls) -> "Rectangle":
        """创建一个新的矩形"""
        return cls(
            ld=(0, 0),
            ru=(0, 0),
        )

    def set_ld(self, lat: float, lon: float) -> "Rectangle":
        self.ld = (lat, lon)
        return self

    def set_ru(self, lat: float, lon: float) -> "Rectangle":
        self.ru = (lat, lon)
        return self

    def set_color(self, color: str) -> "Rectangle":
        self.color = color
        return self
