# 第 8 章　时间序列

例子是 [ts_quarterly.csv](../examples/data/ts_quarterly.csv)，1990Q1 到 2019Q4，共 120 行，**从上到下就是时间**。不要在表格软件里按数值排序。

各列在造数时的身份，写在 [参照页](../examples/reference_checks.md)：`y_rw` 随机游走，`y_trend` 带趋势的平稳序列，`y_ar` 是系数 0.6 的平稳 AR(1)，`coint_y` 与 `coint_x` 协整且斜率真值 0.7，`arima_y` 的差分是 ARMA(1,1)。有限样本里的检验不会「每次都得出教科书结论」。样本只有 120 季，ADF 偶尔会判错，这不是你操作失败。

程序：[examples/prg/08_timeseries.prg](../examples/prg/08_timeseries.prg)。`import` 那一行若在 7.2 失败，用第 3 章的菜单把数值列按顺序读进下面这个工作文件：

```text
wfcreate(wf=tsdemo) q 1990q1 2019q4
```

读完后 `smpl @all`，`y_rw` 的第一个数应接近 `1.287162`。

## 先画图

```text
y_rw.line
y_trend.line
y_ar.line
```

随机游走会飘走，冲击留下了。平稳 AR(1) 会绕着一个水平回来。带趋势的那条整体往上，但偏离趋势的部分会回来。单位根检验是把这个印象做成统计量，不是代替看图。

## 单位根：ADF 和 PP

菜单：打开序列，`View > Unit Root Test`。7.2 的对话框里应能选 ADF、DFGLS（GLS 去趋势的 Dickey-Fuller）、PP、KPSS、ERS、NP。这些名字都在现行 `uroot` 说明里。若你的 7.2 少某一项，记下实际列表。

ADF 的原假设是「有单位根」。拒绝原假设，才说这张表支持平稳（在你选的确定性项之下）。

确定性项三种，命令里写作 `const`、`trend`、`none`：

| 选项 | 检验式里有什么 | 什么时候先试 |
| --- | --- | --- |
| `const` | 只有截距 | 图围绕一个非零水平，没有明显斜线 |
| `trend` | 截距和线性趋势 | 图整体向上或向下 |
| `none` | 都没有 | 序列已经差过分，均值接近 0 |

一种实用顺序是：图上有趋势就从 `trend` 开始；趋势项不显著再减到 `const`；已经差分且在 0 附近再考虑 `none`。这是操作顺序，不是定理。作业里写明你用的哪一种。

滞后不要靠手气。对话框里可以用 Schwarz（SIC）等信息准则自动选。命令里和参考书示例逐字相同、因此优先推荐的，是**固定滞后**：

```text
uroot(adf, const, lag=4) y_rw
uroot(adf, trend, lag=4) y_trend
uroot(adf, const, lag=4) y_ar
uroot(pp, const) y_rw
```

`lag=4` 表示 ADF 回归里放 4 个一阶差分的滞后。季度数据用 4 只是一个起点，不是最优。自动选择的选项名在 7.2 上是 `lagmethod=sic` 还是旧的 `infosel=sic`，没有定论，见待核实清单。用 9 及以后、且 `lagmethod` 能跑的时候，可以写成：

```text
uroot(adf, const, lagmethod=sic) y_rw
```

PP 检验的原假设同样是单位根，但用长期方差修正，而不是在回归里加那些滞后差分。命令参考里 PP、KPSS 都走 `hac=` 这一类谱选项。入门作业把默认的 PP 跑出来即可：

```text
uroot(pp, trend) y_trend
```

KPSS 的原假设**相反**，是平稳（围绕常数或围绕趋势）。ADF 不拒绝、KPSS 拒绝，两边一起指向「更像有单位根」。两个都没拒绝，就是样本太短，不要写成「既平稳又不平稳」。

```text
uroot(kpss, const) y_ar
```

差分后再检验：对随机游走，水平不拒绝单位根时，看一阶差分。`uroot` 的 `dif=1` 表示先差分再检验。也可以自己 `series d_rw = d(y_rw)` 再对 `d_rw` 做 ADF。差分序列通常改用 `const` 或 `none`，不要照搬水平变量的趋势项。

> 截图位 `docs/images/ch08-unit-root.png`。

面板工作文件里的 `uroot` 会变成 LLC、IPS 等面板单位根，和这一章不是同一个对话框。确认 Range 是 `1990Q1 2019Q4`，而不是「120 个截面」。

## 协整

只有同阶单整的序列才谈协整。本例里先对 `coint_y` 和 `coint_x` 分别做 ADF，两者在水平上都应更像单位根，差分后更像平稳。然后才做协整。

不要对「`coint_y` 对 `coint_x` 回归的残差」使用普通 ADF 临界值。残差是估出来的，临界值要比普通 ADF 更严。EViews 的单方程协整检验使用另一套临界值。

菜单：把两条序列放进一个群，`View > Cointegration Test`，选单方程的 Engle-Granger。命令：

```text
coint(method=eg) coint_y coint_x
```

默认的协整方程含有常数项（`trend=const`）。原假设是**没有**协整。拒绝，才支持「存在协整关系」。第一个写在命令里的序列是被解释变量，换成 `coint(method=eg) coint_x coint_y` 是另一个回归方向，统计量会变。

Johansen 检验同时看多个序列，并给出协整秩。命令参考里的确定性假设是字母 a 到 e，不是菜单上的中文：

| 字母 | 命令参考中的设定 |
| --- | --- |
| a | 数据无确定性趋势；协整方程无截距、无趋势 |
| b | 数据无确定性趋势；协整方程有截距、无趋势 |
| c | 数据有线性趋势；协整方程有截距、无趋势 |
| d | 数据有线性趋势；协整方程有截距和趋势 |
| e | 数据有二次趋势；协整方程有截距和趋势 |

入门例子用 `c` 的时候最多。命令：

```text
coint(c, 1) coint_y coint_x
```

括号里的 `1` 是命令参考所写的滞后个数。对话框若让你填滞后区间（两个数），不要假定它就等于这个整数。以对话框里你实际选择的滞后为准，并在作业里写出来。迹统计量和最大特征根是两列检验，原假设都是「协整秩不超过某一整数」。从秩为 0 开始看，拒绝再看秩至多为 1。

临界值默认来自 MacKinnon、Haug 与 Michelis 的响应面。命令参考注明：表上的临界值假定除了截距和趋势之外没有别的外生变量。你若加了额外的外生变量，不要把那张临界值当成精确的。

## ARIMA

7.2 没有「替你选好 p、d、q」的按钮。序列上的自动 ARIMA 预测写在 EViews 9.5 的新功能里。7.2 的做法是：差分阶由单位根决定，再在方程里写 AR、MA。

本例差分一次，再设 AR(1) 与 MA(1)：

```text
equation eq_arima.ls d(arima_y) c ar(1) ma(1)
show eq_arima
```

`ar(1)`、`ma(1)` 是 `ls` 允许的误差项。这是非线性估计，输出里应有收敛信息。没有收敛就不要读 t 值。可以在估计对话框的 Options 里增加迭代次数，或换起始值。命令参考里的 `s` 选项用系数向量 `C` 里的当前值当起始值，这是进阶用法。

造数时 AR 系数是 0.5、MA 系数是 0.4。你的估计应在这个附近晃，不要求小数点后两位相同。看 AR、MA 的根是否在单位圆内（方程的 ARMA 结构视图）。根在单位圆上或外面，差分阶或阶数可能不合适。

季节项用 `sar(4)`、`sma(4)`，写在同一条设定式里。季度作业若只要求非季节 ARIMA，不要顺手加上。

## VAR 与 Granger

VAR 的菜单是 `Quick > Estimate VAR`。内生变量写 `y_ar coint_x`，滞后区间写 `1 2`，外生变量留空时**仍然会加常数**。这和单方程 `ls` 相反：单方程不加 `c` 就没有截距，VAR 默认有截距。不要常数时用选项 `noconst`。

```text
var var_demo.ls 1 2 y_ar coint_x
var var_demo.ls(noconst) 1 2 y_ar coint_x
```

`1 2` 表示使用第 1 到第 2 阶滞后。在线帮助的示例 `var mvar.ls 1 3 m1 gdp` 就是「滞后 1 至 3」。

Granger 因果不是日常说的因果关系。它问的是：在已经放入自身滞后之后，对方的滞后还能不能帮助预测。

对一组序列做两两检验：

```text
group g_cause y_ar coint_x
g_cause.cause(2)
```

括号里的 `2` 是滞后阶。在线帮助的示例是 `g1.cause(4)`。每个方向一张检验，原假设是「行里写的那个序列不是另一序列的 Granger 原因」（输出表头以软件为准，请读表头而不是背中文）。

VAR 对象上还有一块外生性检验，菜单英文未在 7.2 上核对，见待核实清单。能用 `cause` 完成作业时，就用 `cause`。

这两条序列一条是平稳 AR、一条是随机游走，水平 VAR 的统计性质并不好。这里为了让程序能跑通、让你看见 Granger 表长什么样。正式作业应先差分或改用已经判断为平稳的序列，或在协整成立时改做向量误差修正。误差修正的菜单在 VAR 估计里选 Vector Error Correction。命令比普通 VAR 更容易设错确定性项，7.2 作业若只要求 Johansen，做到协整检验即可，不必勉强写一条没有核对过的 `ec` 命令。

## 这一章不要用的新功能

MIDAS、ARDL 自动滞后、方程里的自动 ARIMA，都不在 7.2 里。它们出现在 EViews 9.5 相对 EViews 8 的新功能说明中。

[上一章](07-hypothesis-tests.md) · [下一章：面板](09-panel.md)
