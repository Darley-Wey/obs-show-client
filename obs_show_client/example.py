import math
import time

from obs_show_client import ShowClient
from obs_show_client.models import Unit, Route, Rectangle, Reset


def create_patrol_points(center_lat: float, center_lon: float, radius: float, points: int = 4) -> list:
    """创建巡逻路径点"""
    result = []
    for i in range(points):
        angle = i * (360 / points)
        rad = math.radians(angle)
        lat = center_lat + (radius / 111000) * math.sin(rad)  # 约111km每度
        lon = center_lon + (radius / (111000 * math.cos(math.radians(center_lat)))) * math.cos(rad)
        result.append([lat, lon])
    return result


def main():
    # 创建客户端
    client = ShowClient()

    # 初始化，设置场景中心和范围
    reset = Reset.create() \
        .set_center(21.4, -157.85) \
        .set_range(80000, 80000)
    client.reset(reset)

    # 创建一个警戒区域
    warning_zone = Rectangle.create() \
        .set_ld(21.3, -157.9) \
        .set_ru(21.5, -157.8) \
        .set_color("rgba(255, 0, 0, 0.5)")  # 半透明红色

    # 创建巡逻路线
    patrol_points = create_patrol_points(21.4, -157.85, 10000)  # 10km半径
    patrol_route = Route(path=patrol_points).set_color("blue")

    # 创建实体，所有models支持直接创建和链式创建两种方式
    # 创建友方巡逻机，链式创建
    # icon 对应桌面端安装目录下的resources/icons目录文件名，side为子目录名
    # name 显示于实体图标上方，可附加一些其他状态信息
    patrol_aircraft = Unit.create().set_uid("patrol_1") \
        .set_name("巡逻机") \
        .set_icon("plane") \
        .set_position(patrol_points[0][0], patrol_points[0][1]) \
        .set_side("blue") \
        .set_circle_size(5000) \
        .set_course(0)

    # 创建敌方目标，直接创建
    target = Unit(
        uid="target_1",
        name="不明目标",
        position=(21.35, -157.83),
        icon="tank",
        side="red",
        circle_size=3000,
        course=315
    )

    # 创建状态文本
    status_text = "时间: 00:00"

    # 发送初始场景，支持链式调用
    client.send_rectangle(warning_zone) \
        .send_route(patrol_route) \
        .append_unit(patrol_aircraft) \
        .append_unit(target).update_unit() \
        .append_text(status_text).update_text() \
        .send_message("开始巡逻任务")

    # 模拟场景演变
    for i in range(len(patrol_points) * 3):  # 巡逻三圈
        time.sleep(1)  # 每秒更新一次

        # 更新目标位置（简单的直线运动）
        target.set_position(21.35 + i * 0.01, -157.83 - i * 0.01)

        # 更新巡逻机位置
        current_point = patrol_points[i % len(patrol_points)]
        next_point = patrol_points[(i + 1) % len(patrol_points)]

        # 计算航向
        dx = next_point[1] - current_point[1]
        dy = next_point[0] - current_point[0]
        course = math.degrees(math.atan2(dx, dy)) % 360

        patrol_aircraft.set_position(current_point[0], current_point[1]) \
            .set_course(course).set_target_line(target.position[0], target.position[1])

        # 更新状态文本
        minutes = i // 60
        seconds = i % 60
        status_text = f"时间: {minutes:02d}:{seconds:02d}"

        # 发送更新
        client.update_unit([patrol_aircraft, target]).update_text(status_text)
        # 当目标进入警戒区时发出警告
        if 21.3 <= target.position[0] <= 21.5 and -157.9 <= target.position[1] <= -157.8:
            client.send_message("警告：发现目标进入警戒区！")



if __name__ == "__main__":
    main()
