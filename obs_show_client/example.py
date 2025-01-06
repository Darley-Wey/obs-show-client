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

    try:
        # 设置场景中心和范围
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
        patrol_route = Route.create(patrol_points).set_color("blue")
        for point in patrol_points:
            patrol_route.point(point[0], point[1])
        patrol_route.point(patrol_points[0][0], patrol_points[0][1])  # 闭合路线

        # 创建友方巡逻机
        patrol_aircraft = Unit.create("patrol_1") \
            .set_name("巡逻机") \
            .set_icon("plane") \
            .set_position(patrol_points[0][0], patrol_points[0][1]) \
            .set_side("blue") \
            .set_circle_size(5000) \
            .set_course(0)

        # 创建敌方目标
        target = Unit.create("target_1") \
            .set_name("不明目标") \
            .set_position(21.35, -157.83) \
            .set_icon("tank") \
            .set_side("red") \
            .set_circle_size(3000) \
            .set_course(315)

        # 创建状态文本
        status_text = "时间: 00:00"

        # 发送初始场景
        client.send_rectangle(warning_zone) \
            .send_route(patrol_route) \
            .append_unit(patrol_aircraft) \
            .append_unit(target).update_unit() \
            .append_text(status_text).update_text() \
            .send_message("开始巡逻任务")

        # 模拟场景演变
        for i in range(len(patrol_points) * 2):  # 巡逻两圈
            time.sleep(1)  # 每秒更新一次

            # 更新巡逻机位置
            current_point = patrol_points[i % len(patrol_points)]
            next_point = patrol_points[(i + 1) % len(patrol_points)]

            # 计算航向
            dx = next_point[1] - current_point[1]
            dy = next_point[0] - current_point[0]
            course = math.degrees(math.atan2(dx, dy)) % 360

            patrol_aircraft.set_position(current_point[0], current_point[1]) \
                .set_course(course)

            # 更新目标位置（简单的直线运动）
            target.set_position(21.35 + i * 0.01, -157.83 - i * 0.01)

            # 更新状态文本
            minutes = i // 60
            seconds = i % 60
            status_text = f"时间: {minutes:02d}:{seconds:02d}"

            # 发送更新
            client.append_unit(patrol_aircraft) \
                .append_unit(target) \
                .append_text(status_text) \
                .update_unit().update_text()
            # 当目标进入警戒区时发出警告
            if 21.3 <= target.position[0] <= 21.5 and -157.9 <= target.position[1] <= -157.8:
                client.send_message("警告：发现目标进入警戒区！").append_text(status_text).update_text()

    except KeyboardInterrupt:
        print("\n程序已停止")


if __name__ == "__main__":
    main()
