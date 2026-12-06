[在线阅读](https://bearkid6.github.io/eviews-cn-guide/)

# EViews 中文实操手册

给计量经济学初学者的一份中文操作说明：用 EViews 7.2 把截面、时间序列和面板作业做完，菜单和命令并列，并标明新版本哪里不一样。

[![文档、对照表、速查表：CC BY-SA 4.0](https://img.shields.io/badge/文档、对照表、速查表-CC%20BY--SA%204.0-lightgrey.svg)](LICENSES/CC-BY-SA-4.0.txt)
[![代码、程序、示例数据：MIT](https://img.shields.io/badge/代码、程序、示例数据-MIT-blue.svg)](LICENSES/MIT.txt)
[![以 EViews 7.2 为主](https://img.shields.io/badge/EViews-7.2%20为主-orange.svg)](docs/to-verify.md)

仓库侧栏的 License 会显示 **Other**。GitHub 遇到两份不同的许可证时，不会收成其中一份。上面两枚徽章就是划分：文档、对照表、速查表是 CC BY-SA 4.0；脚本、`.prg` 和示例 CSV 是 MIT。

<a id="nav"></a>

## 内容导航

| 章 | 覆盖什么 |
| --- | --- |
| [第 1 章](docs/01-install-and-interface.md) | 安装、主窗口、Sample 和 Range |
| [第 2 章](docs/02-workfile.md) | 截面、年度、季度、月度、平衡面板 |
| [第 3 章](docs/03-import.md) | 导入 Excel、CSV |
| [第 4 章](docs/04-generate-series.md) | `genr`、对数、差分、滞后 |
| [第 5 章](docs/05-descriptive-and-graphs.md) | 描述统计与图形 |
| [第 6 章](docs/06-ols.md) | OLS，以及输出表每一行的含义 |
| [第 7 章](docs/07-hypothesis-tests.md) | Wald、White、BPG、DW、LM、多重共线 |
| [第 8 章](docs/08-time-series.md) | ADF、PP、协整、ARIMA、VAR、Granger |
| [第 9 章](docs/09-panel.md) | 固定效应、随机效应、Hausman |
| [第 10 章](docs/10-logit-probit.md) | Logit、Probit |
| [第 11 章](docs/11-troubleshooting.md) | 常见报错与排查 |
| [命令速查](cheatsheet/commands.md)、[一页打印版](cheatsheet/printable.md) | 按用途分类的命令 |
| [对照表](glossary/README.md) | 菜单、对话框、输出表的中英对照 |
| [示例数据与程序](examples/README.md) | 合成 CSV 和对应的 `.prg` |
| [待核实清单](docs/to-verify.md) | 还不能当成 7.2 定论的条目 |

每章都是「菜单一步一步」加上「可以复制的命令」。截图位置留了文件名，仓库里没有伪造的界面图，欢迎按 [命名约定](docs/images/README.md) 补真图。

这不是汉化包。界面保持英文，[中英对照表](glossary/README.md) 用来查菜单、对话框和输出表。汉化软件会碰到许可问题，所以不提供、也不链接任何汉化补丁。

<a id="quickstart"></a>

## 五分钟跑通第一个 OLS

目标：对仓库里的人造工资数据做一次最小二乘，并知道结果有没有导错。不需要先读完后面的章。

数据是脚本生成的 200 行截面，不是统计年鉴。[参照计算](examples/reference_checks.md) 用同一份 CSV 按普通最小二乘公式算过，**不是 EViews 的截图**。你的系数应接近：

| 变量 | 参照系数 |
| --- | ---: |
| 截距 | 635.92 |
| educ（受教育年限） | 188.29 |
| exper（工龄） | 25.23 |
| female（女性为 1） | −130.02 |

R² 约 0.937，进入估计的观测数应是 200。差到小数点后第一位，就回到第 3 章检查导入。

### 用菜单做

按下面的菜单做即可。

1. 启动 EViews。`Help > About EViews` 看版本。
2. `File > Open > Foreign Data as Workfile`，选 [examples/data/ols_cross_section.csv](examples/data/ols_cross_section.csv)。7.2 若没有这项，用 `File > Import > Import from file`。向导里让**第一行作为变量名**。
3. 确认工作文件里有 `wage`、`educ`、`exper`、`female`。
4. `Quick > Estimate Equation`。设定式填：

```text
wage c educ exper female
```

5. 方法保持 Least Squares，点 OK。

`c` 是截距。不写它，就是过原点回归，系数会对不上表。

现行官网的 Student Version Lite 不能运行程序，也不能保存工作文件。Lite 上只走菜单，把系数抄下来。

### 用命令做（可选）

会写命令、并且用的不是 Student Version Lite 时，可以不点菜单。先把目录改到数据文件夹（路径改成你自己的）：

```text
cd "D:\evdata"
wfopen ols_cross_section.csv
smpl @all
equation eq_wage.ls wage c educ exper female
show eq_wage
```

同一段命令在 [examples/prg/00_quick_ols.prg](examples/prg/00_quick_ols.prg)。`wfopen` 读这种 CSV 没有在 7.2 上实机跑过，失败就用上面的菜单，这是已知的空白，记在 [待核实清单](docs/to-verify.md)。

<a id="versions"></a>

## 版本说明

主路径按 **EViews 7.2** 来写：规则日期的工作文件、`ls`、`wald`、`white`、单位根、Johansen 的 a–e、面板的 `cx=f` / `cx=r`、`binary(d=l)` 这些，在公开的命令和对象参考里能对上，而且不属于「某次大版本才新加」的功能。

已经能说清的差异：

- **读** xlsx 从 EViews 7 开始。把工作文件**另存为** xlsx 从 EViews 8 开始。
- 命令捕获窗口、MIDAS、ARDL、序列上的自动 ARIMA 预测，出现在 EViews 9.5 相对 EViews 8 的新功能说明里。7.2 没有。ARIMA 请手写 `ar()` 和 `ma()`。
- EViews 13 可以选用窗格和标签界面，经典多窗口还在。7.2 只有多窗口。
- 2026 年 12 月官网已经在介绍 EViews 15。15 和 14 的菜单差异，这份手册没有逐项核对。

7.2 的对话框英文、`wfopen` 对 csv 的行为、`lagmethod` 还是 `infosel`，凡是没有屏幕或没有 7.2 原书可以钉死的，都标了「待核实」，汇总在 [docs/to-verify.md](docs/to-verify.md)。请不要把那一页上的句子当成已经验证的操作。

命令依据列在 [docs/sources.md](docs/sources.md)。正文没有大段摘录官方手册。

<a id="license"></a>

## 许可

- 教程、对照表、速查表和其他 Markdown 说明： [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt)
- `examples/generate_data.py`、`examples/prg` 里的程序，以及脚本生成的 CSV： [MIT](LICENSES/MIT.txt)

说明写在 [LICENSE](LICENSE)。适用哪一类文件，以这份说明为准，不因为侧栏显示 Other 而改变。

<a id="contrib"></a>

## 贡献

发现菜单和书上不一致，用 Issue 模板「报错纠正」，写上 `Help > About EViews` 的版本号和屏幕上的英文。想补一节，用「补充内容」。细节在 [CONTRIBUTING.md](CONTRIBUTING.md)。

<a id="thanks"></a>

## 致谢与免责声明

示例数据由 `examples/generate_data.py` 合成，种子固定，可以重复生成。没有使用教材光盘或统计年鉴里的表。

EViews 是 S&P Global Inc. 的注册商标（EViews 13 Getting Started，2022）。更早的版本声明里，商标权人写作 IHS Global Inc.。Windows、Excel 是 Microsoft 的商标。

本项目与 S&P Global 及 EViews 官方无关，不是官方文档、官方培训或授权汉化。软件的安装、许可和注册以你购买或学校提供的版本为准。手册里的操作是教学说明，不保证对你的数据得出特定数值；作业和论文中的表，请以你自己打开的 EViews 为准。

参照页上的系数是为了检查「文件有没有读错」，不是让你抄进实验报告代替软件输出。
