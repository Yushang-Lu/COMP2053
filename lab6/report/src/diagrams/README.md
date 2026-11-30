# Lab6 设计图（TikZ）

运行 `bash build.sh`，用 XeLaTeX 编译，生成 `lab6/report/diagrams.pdf`。
安装了 Poppler 时，同时生成 `lab6/report/images/system-block.png` 和 `recv-fsm.png` 预览。
辅助文件在已经忽略的 `lab6/report/src/.build/diagrams/` 下。

- `main.tex`：字体、公共样式和两页入口；中文使用宋体。
- `system-block.tex`：对应 `lab6/code/top.v` 的六个子模块及信号连接。
- `recv-fsm.tex`：对应 `lab6/code/uart_recv.v` 的状态转移与时序动作。

源码坐标单位为 mm，纵轴朝下。修改模块位置、文字或箭头后重新编译即可。
在报告中插入矢量图可使用 `\includegraphics[page=1,width=\linewidth]{../diagrams.pdf}`，
第二页将 `page=1` 改为 `page=2`。以上路径相对报告主源码 `lab6/report/src/main.tex`。

框图在图下注明扫描器的总线拼接，公共时钟、复位连线省略。
状态图把输出动作单独说明：有效数据在停止位中点输出，状态到停止位结束才回到 IDLE。
图由代码绘制，表达设计逻辑，不作为实测证据。
