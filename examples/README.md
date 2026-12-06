# 示例数据和程序

数据都是脚本造的，不是统计年鉴，也不是某本教材光盘里的表。生成方式和参照数字写在 [reference_checks.md](reference_checks.md)。

| 文件 | 内容 | 用在 |
| --- | --- | --- |
| [data/ols_cross_section.csv](data/ols_cross_section.csv) | 200 行截面：受教育年限、工龄、性别、工资 | 第 3–7 章，五分钟上手 |
| [data/ts_quarterly.csv](data/ts_quarterly.csv) | 1990Q1–2019Q4，120 行，文件顺序即时间顺序 | 第 8 章 |
| [data/panel_provinces.csv](data/panel_provinces.csv) | 20 个个体 × 2005–2019 年 | 第 9 章 |
| [data/binary_choice.csv](data/binary_choice.csv) | 400 行 0/1 因变量 | 第 10 章 |

重新生成（需要 Python 3 和 numpy）：

```bash
python3 generate_data.py
```

种子写在脚本里。不要手工改 CSV 又不改参照页，否则核对表会对不上。

## 程序

`prg/` 里的文件与教程对应。运行前在命令窗口把当前目录改到 `examples/data`：

```text
cd "D:\你的路径\eviews-cn-guide\examples\data"
```

然后 `File > Open` 打开 `prg` 里的文件，在程序窗口点 Run。

这些程序没有在 EViews 里执行过。`wfopen` 读 CSV 在 7.2 上是否一次成功，见 [待核实清单](../docs/to-verify.md)。失败时用第 3 章的菜单导入，再从程序里「估计」那一段往下执行。

现行 Student Version Lite 不能运行程序，也不能保存工作文件。那种安装请只走菜单。

程序是 UTF-8。若 7.2 把中文注释读乱并报语法错误，把命令行抄进命令窗口即可，那些行都是 ASCII。
