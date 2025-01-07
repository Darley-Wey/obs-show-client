from .base import Model


class Route(Model):
    path: list[list[float]]  # 路径点
    color: str = "red"  # 默认红色, 支持css颜色值

    @classmethod
    def create(cls) -> "Route":
        """创建一个新的路径"""
        return cls(
            path=[],
        )

    def set_path(self, path: list[list[float]]) -> "Route":
        self.path = path
        return self

    def set_color(self, value: str) -> "Route":
        self.color = value
        return self
