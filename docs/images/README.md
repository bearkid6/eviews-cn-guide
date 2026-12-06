# 截图怎么命名

本仓库**不放伪造截图**。作者写手册时没有运行 EViews。需要看界面的地方，章节里用下面的文件名占位。你在自己的正版或机房授权软件上截了图，按同名文件提交即可。

请用 PNG。画面里不要出现序列号、注册码、许可协议全文。用户名可以打码。

| 文件 | 画面里要有什么 |
| --- | --- |
| `ch01-main-window.png` | 主窗口：菜单栏、命令行、空白工作区 |
| `ch01-workfile-window.png` | 工作文件窗口，能看清 Range 和 Sample |
| `ch02-new-workfile.png` | File > New > Workfile 对话框，年度示例 |
| `ch03-import-wizard.png` | 导入 CSV 的向导，能看出第一行被当成变量名 |
| `ch04-generate-series.png` | Quick > Generate Series 对话框，里面是一条 `log` 或 `d()` |
| `ch05-histogram.png` | 某条序列的 Histogram and Stats |
| `ch06-estimate-dialog.png` | Estimate Equation，设定式为 `wage c educ exper female` |
| `ch06-ols-output.png` | 该方程的 Estimation Output 全表 |
| `ch07-wald.png` | Wald 检验结果 |
| `ch07-white.png` | White 异方差检验结果 |
| `ch07-vif.png` | Variance Inflation Factors 表 |
| `ch08-unit-root.png` | ADF 对话框或结果，能看出截距/趋势和滞后 |
| `ch09-panel-options.png` | 面板方程的 Panel Options，截面固定效应被选中 |
| `ch09-hausman.png` | Hausman 检验结果 |
| `ch10-binary-dialog.png` | BINARY 方法，分布选在 Logit |
| `ch10-logit-output.png` | Logit 输出，能看见收敛信息和 McFadden R-squared |

章节里的占位写法是：

> 截图位 `docs/images/文件名.png`：画面要求见 `docs/images/README.md`。

有了真图之后，在对应章节里把占位换成图片。路径相对的是 `docs/` 里的章节，例如第 6 章应写 `images/ch06-ols-output.png`。

图片放在本目录，不要热链接到别人的博客。
