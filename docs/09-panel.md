# 第 9 章　面板数据

文件 [panel_provinces.csv](../examples/data/panel_provinces.csv) 是长表：20 个 `provid`，每年 2005–2019 一行，共 300 行。`y`、`x1`、`x2` 是造出来的。个体效应被加进了 `x1`，所以「把所有人堆在一起做 OLS」会把 `x1` 的系数抬高。造数时的斜率是 0.6 和 0.3。

程序：[examples/prg/09_panel.prg](../examples/prg/09_panel.prg)

## 导入并声明成面板

菜单：

1. 按第 3 章把 csv 读成**非日期**工作文件，300 行。序列名应是 `provid`、`year`、`y`、`x1`、`x2`。
2. 工作文件窗口 `Proc > Structure/Resize Current Page`。
3. 结构选 Dated panel（带日期的面板）。截面 ID 选 `provid`，日期用 `year`，频率年度。

命令参考里的同型写法是：

```text
pagestruct provid @date(year)
```

成功之后，Range 里会出现截面个数和年度范围的乘积信息，而不再是笼统的 300 个无日期观测。若软件提示 ID 重复或日期无法识别，不要继续估计。常见原因是 `year` 被读成了文本，或同一 `provid` 有两年写成了同一年。

不要用 `wfcreate a 2005 2019 20` 再按 csv 的行序往下贴。那种工作文件的内部排列未必是「先个体、后年份」，贴错了系数是沉默的错。

## 三种估计

混合 OLS，忽略个体差异：

```text
equation eq_pooled.ls y c x1 x2
```

个体固定效应、个体随机效应。`cx` 是截面，`per` 是时期；`f` 固定，`r` 随机：

```text
equation eq_fe.ls(cx=f) y c x1 x2
equation eq_re.ls(cx=r) y c x1 x2
```

时期固定效应是 `per=f`，双向固定效应是 `ls(cx=f, per=f)`。本例没有造时期冲击，作业若只要求个体效应，不要顺手打开 `per`。

菜单：`Quick > Estimate Equation`，设定式仍是 `y c x1 x2`，点 Panel Options。Cross-section 选 Fixed 或 Random。7.2 对话框的英文见待核实清单，选项的含义就是上面这四个字母。

> 截图位 `docs/images/ch09-panel-options.png`。

固定效应估计的是「每个个体减去自己的时间均值」之后的斜率。不随时间变化的变量（例如某人的性别，若在所有年份都相同）会被减掉，系数不会出现，或软件直接把它丢掉。这不是故障。

参照页给了组内估计的斜率，大约是 x1 = 0.632、x2 = 0.422。请只比较这两列。EViews 还会报告截距和个体效应的某种写法，截距不必和参照页相等。混合 OLS 的 x1 会明显大于固定效应的 x1，这就是个体效应漏进 `x1` 的结果。

随机效应默认用哪一种方差公式：命令参考把 Swamy-Arora（`rancalc=sa`）写成默认，另外还有 Wansbeek-Kapteyn（`wk`）和 Wallace-Hussain（`wh`）。7.2 对话框打开时是否已经选中 Swamy-Arora，未核对。作业里写一句你用的是默认即可，除非老师指定。

截面个数必须够。随机效应若报错，大意是截面数要大于组间估计的系数个数。官方论坛里出现过的英文是 “Random effects estimation requires number of cross sections>number of coefs ...”。本例只有 2 个斜率加截距、20 个个体，不应触发。你若在自己的数据上看到它，减少解释变量，或改用 `rancalc=wh` 再试，并在作业里说明你换过方差公式。

## Hausman

原假设是：随机效应与解释变量不相关，从而随机效应估计量一致。拒绝的话，用固定效应。

必须先有一个**随机效应**方程，再检验：

```text
eq_re.ranhaus
```

菜单：在 `eq_re` 的窗口，`View > Fixed/Random Effects Testing > Correlated Random Effects - Hausman Test`。这条菜单的连字符没有 7.2 截图，对不上就在该 View 子菜单里找 Hausman 这个词。

> 截图位 `docs/images/ch09-hausman.png`。

输出是 χ²、自由度和 p 值。双向随机效应时会有截面、时期和联合三行，命令参考就是这样说明的。本例只有截面随机效应，应主要看截面那一行。

官方说明：使用稳健标准误时，这个检验的结果可能靠不住。不要在 `ls(cx=r, cov=white)` 一类设定上把 Hausman 的 p 值写成定论。先用默认协方差做 Hausman，决定 FE 还是 RE，再考虑要不要对选定的模型换稳健标准误。

固定效应「是否全都为 0」是另一个检验：

```text
eq_fe.fixedtest
```

它用已估计的固定效应方程。菜单英文未逐字核对。原假设是这些个体截距没有差异。本例的个体效应是造进去的，这个检验倾向于拒绝，但不保证小样本每次都拒绝。

## 和参照页对照时的预期

| 估计 | x1 的系数大致在哪 |
| --- | --- |
| 混合 OLS | 偏高，参照页约 0.95 |
| 个体固定效应 | 靠近 0.6，参照页组内估计约 0.63 |
| 随机效应 | 介于两者之间或偏向混合，请以你的输出为准 |

不要为了「更接近 0.6」去改样本。报告你实际估计的那一列，并写 Hausman 的 p 值。

## 练习

1. 加上 `per=f`，看斜率变了多少。
2. `provid` 在同一个体的各年里是常数。试 `equation eq_bad.ls(cx=f) y c x1 provid`。固定效应下这个常数解释变量不应当得到可用的斜率。

[上一章](08-time-series.md) · [下一章：Logit 与 Probit](10-logit-probit.md)
