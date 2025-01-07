from .base import Model


class Reset(Model):
    center: tuple[float, float] # 中心点经纬度，切换地图位置
    range: tuple[float, float] = (5000.0, 5000.0)  # 画面范围（米），用于自动调整初始缩放

    @classmethod
    def create(cls) -> "Reset":
        """创建一个新的重置参数"""
        return cls(
            center=(0, 0)
        )

    def set_center(self, lat: float, lon: float) -> "Reset":
        self.center = (lat, lon)
        return self

    def set_range(self, x: float, y: float) -> "Reset":
        self.range = (x, y)
        return self
