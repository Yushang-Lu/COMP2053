# 用户提供的代码截图

以下原图均由用户于 2026-11-30 提供，从桌面复制至本目录，内容未修改。

| 原文件 | 本目录文件 | 内容 |
|---|---|---|
| 截屏2026-11-30 16.47.29.png | uart-recv-1.png | uart_recv.v 第 1–39 行 |
| 截屏2026-11-30 16.47.45.png | uart-recv-2.png | uart_recv.v 第 41–73 行 |
| 截屏2026-11-30 16.48.14.png | uart-recv-3.png | uart_recv.v 第 75–104 行 |
| 截屏2026-11-30 16.48.33.png | receive-display.png | receive_display.v 第 1–39 行 |
| 截屏2026-11-30 16.48.54.png | segment-scan.png | segment_scan.v 第 31–65 行 |
| 截屏2026-11-30 16.49.10.png | send-count.png | message_sender.v 第 57–68 行 |
| 截屏2026-11-30 16.49.35.png | top-connections.png | top.v 第 44–70 行 |

报告使用 `../module-design/` 中的代码局部图，裁切位置见
`../../src/prepare_module_images.py`。UART 接收代码的六个局部图合起来保留
全部非空代码行；其他局部图按分析对象选取，保留原行号。

顶层原图带有编辑器的 Unknown module type 提示。报告仅选取第 48–49、
55–56、67–70 行的信号连接，分段之间留白，不把编辑器提示视为 Vivado 结果。
用户提供的 recv-fsm.png 与仓库已有状态图完全一致，沿用现有矢量图。
