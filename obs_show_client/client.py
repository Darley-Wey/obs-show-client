import socket
import threading
from typing import Optional, Union

from .models import Packet, Unit, Route, Rectangle, Reset


class ShowClient:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        """单例模式"""
        if not cls._instance:
            with cls._lock:
                if not cls._instance:
                    cls._instance = super(ShowClient, cls).__new__(cls)
        return cls._instance

    def __init__(self, host: str = "127.0.0.1", port: int = 41234):
        """
        初始化客户端
        
        Args:
            host: 服务器地址，默认本地
            port: 服务器端口，默认41234
        """
        if hasattr(self, '_initialized') and self._initialized:
            return
        self._address: tuple[str, int] = (host, port)
        self._socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self._units: list[Unit] = []
        self._texts: list[str] = []
        self._initialized = True

    def _send_packet(self, packet: Packet) -> None:
        """发送数据包到服务器"""
        data = packet.model_dump_json(by_alias=True)
        self._socket.sendto(data.encode(), self._address)

    def append_unit(self, unit: Union[Unit, list[Unit]]) -> 'ShowClient':
        """添加单位带待发送列表"""
        if isinstance(unit, Unit):
            unit = [unit]
        self._units.extend(unit)
        return self

    def update_unit(self, unit: Optional[Union[Unit, list[Unit]]] = None) -> 'ShowClient':
        """更新单位
        每次更新都会清空之前的单位，不再传递的uid视为死亡
        """
        if unit is not None:
            if isinstance(unit, Unit):
                unit = [unit]
            self._units = unit
        packet = Packet(units=self._units.copy())
        self._send_packet(packet)
        self._units = []
        return self

    def append_text(self, text: Union[str, list[str]]) -> 'ShowClient':
        """添加文本到待发送列表"""
        if isinstance(text, str):
            text = [text]
        text = text.copy()
        self._texts.extend(text)
        return self

    def update_text(self, text: Optional[Union[str, list[str]]] = None) -> 'ShowClient':
        """更新文本(左上角分排显示，可用于显示时间)
        每次更新都会清空之前的文本信息"""
        if text:
            if isinstance(text, str):
                text = [text]
            self._texts = text
        packet = Packet(texts=self._texts.copy())
        self._send_packet(packet)
        self._texts = []
        return self

    def send_route(self, route: Route) -> 'ShowClient':
        """发送路径"""
        packet = Packet(route=route)
        self._send_packet(packet)
        return self

    def send_rectangle(self, rectangle: Rectangle) -> 'ShowClient':
        """发送矩形"""
        packet = Packet(rectangle=rectangle)
        self._send_packet(packet)
        return self

    def send_message(self, message: str) -> 'ShowClient':
        """发送消息，永久显示在事件面板"""
        packet = Packet(message=message)
        self._send_packet(packet)
        return self

    def reset(self, reset: Reset) -> 'ShowClient':
        """重置"""
        packet = Packet(reset=reset)
        self._send_packet(packet)
        return self
