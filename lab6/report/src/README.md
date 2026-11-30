# 实验报告 LaTeX 源码

在本目录运行 `bash build.sh`，使用 XeLaTeX 编译，输出到 `../report.pdf`。
构建脚本先更新矢量框图，再编译报告两次。中间文件位于 `.build/`，已忽略。

- `main.tex`：页眉、宋体正文及可跨页的模板表格。
- `sections/function-overview.tex`：基本功能概述。
- `sections/system-design.tex`：系统设计说明，前面放硬件框图。
- `sections/module-design.tex`：模块设计、代码截图、状态图和 RTL 分析。
- `sections/simulation.tex`：接收测试结果、接收波形及组别与学号发送分析。
- `diagrams/`：系统硬件框图与接收状态图的 TikZ 源码。
- `assets/cover.pdf`：原模板第 1 页，直接嵌入以保持原样。
- `prepare_module_images.py`：裁取代码和 RTL 局部图、添加红框；需要 Pillow。
- `prepare_simulation_images.py`：保留原时间轴裁取仿真关键轨道和局部波形；需要 Pillow。

正文连续排版，图文均在表格框内；“仿真调试”按用户要求另起一页，其他部分自然续页。
代码截图采用左图右文，长图按完整代码块分段，原始截图保存在
`../images/code/`。RTL 原图保留，裁切和标红结果位于 `../images/module-design/`。
更改裁切或红框位置后，先运行图片脚本，再构建 PDF。

中文正文优先使用本机 WPS 宋体，模板标题和黑字提示使用仿宋；
缺少本机字体时回退到 Fandol。西文优先使用 Times New Roman。
原模板第 2 页已删除；后续红蓝说明及示例图已删除，黑色提示保留。

生成 PDF 后须逐页检查，不以编译成功代替图像清晰度、边框和分页检查。
尚未填写的章节仍为模板空栏；页数会随正文长度自然变化。
