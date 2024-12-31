from .base import Model


class Route(Model):
    path: list[list[float]]  # 路径点，经纬度
    color: str = "red"  # 颜色，支持css颜色值

    @classmethod
    def create(cls, path: list[list[float]]) -> "Route":
        """创建一个新的路径"""
        return cls(path=path)

    def point(self, lat: float, lon: float) -> "Route":
        self.path.append([lat, lon])
        return self

    def set_color(self, value: str) -> "Route":
        self.color = value
        return self
