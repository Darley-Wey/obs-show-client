## obs-show-client
[obs-show](https://gitlab.inspir.work/tactics/tactics-tools/obs-show) python SDK，用于与 obs-show 进行 UDP 通信。

![截图](screenshot.png)
### 使用方式
#### 1. 安装 obs-show 桌面端
从[releases](https://gitlab.inspir.work/tactics/tactics-tools/obs-show-client/-/releases)下载最新的安装包安装运行

#### 2. 安装 obs-show-client
- 使用 pip 安装(替换 tag 为具体版本号)
    ```bash
    pip install git+https://gitlab.inspir.work/tactics/tactics-tools/obs-show-client.git@tag
    ```

- 或从[releases](!https://gitlab.inspir.work/tactics/tactics-tools/obs-show-client/-/releases)下载whl包安装
    ```bash
    pip install 包名.whl
    ```

### 使用示例
参考[example.py](obs_show_client/example.py)

### 桌面端快捷键功能
- F1 开关历史轨迹显示
- F2 右小角经纬度坐标度分秒与小数点形式切换
- F3 开关显示红方实体上的圆形和扇形（点击选中实体时其圆形和扇形一直显示）
- F4 开关显示蓝方实体上的圆形和扇形
- F5 刷新（重启窗口内部页面）
- F11 开关全屏
- F12 开关浏览器开发者工具

### 注意事项
- 当前使用的地图源为在线谷歌卫星地图，需要网络畅通。
- 传输位置数据统一为小数点形式的tuple或list，先纬度后经度，北纬东经为正。
- 右下角的高度信息为地理高度，通过高程图瓦片（关闭了渲染）的像素值反算得到的，也需要联网才有数据。
- 过多的历史轨迹点在OpenLayers底层有内存泄漏问题，可能会持续增长到2-3G左右，然后会触发内存回收，程序不会出问题，就是会占内存。
- 测距工具使用中右击重置此次测距，非使用中右击清除历史测距。
- 若需替换或添加实体图标，将png格式图标放到桌面端安装目录下的resources/icons目录内

### TODO
- [ ] 支持切换至纯色背景，方便无需地图时离线环境可直接使用。
- [ ] 开发瓦片地图抓取工具，抓取指定地理位置瓦片地图并本地部署瓦片服务，支持切换地图源。
