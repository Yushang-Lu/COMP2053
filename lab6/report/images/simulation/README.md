# 仿真波形局部图

原图保存在上一层目录：`tcl_console.png`、`wave_1.png`、`wave_2.png`、`wave_3.png`。
这些是用户提供的 Vivado 截图，不是重新运行仿真或绘制的示意波形。

`src/prepare_simulation_images.py`（相对报告目录）从原图裁取以下内容：

- `receive-frame-a.png`、`receive-frame-b.png`：同一接收帧的前后连续时间段。
- `receive-valid-detail.png`：有效脉冲、时钟及数据更新的放大区域。
- `send-message-a.png`、`send-message-b.png`：同一轮组别与学号发送的前后连续时间段。
- `send-tail-detail.png`：同一发送波形的末尾局部。

保留原始时间刻度、信号名称、波形和值，只去掉编辑器工具栏、非分析对象的轨道，
以及对应画面外光标位置的 Value 列。保留的轨道沿用同一横向时间位置，未改写任何数值。
原始截图保持不变。控制台截图直接引用原图。
