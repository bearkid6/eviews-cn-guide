# 第 10 章　Logit 与 Probit

因变量只有 0 和 1 时，线性回归的拟合值可以落到 0 到 1 外面，不能当成概率。Logit 和 Probit 把一条线性指数套进分布函数，输出限制在 (0, 1)。

文件 [binary_choice.csv](../examples/data/binary_choice.csv) 有 400 行。造数时的指数是 `-0.2 + 1.1*x1 - 0.6*x2`，误差是标准 Logistic，所以总体模型是 logit，不是 probit。样本里 y=1 的个数见参照页（这次生成是 182）。

程序：[examples/prg/10_binary.prg](../examples/prg/10_binary.prg)

## 因变量必须是 0 和 1

EViews 要求二值因变量取 0 和 1，其他数值的观测会从估计里丢掉。若你的数据是 1 和 2，先变换：

```text
series y01 = y_raw - 1
```

具体怎么减，取决于你的编码。目标是「发生了」等于 1，「没发生」等于 0。字符型的「是/否」要在导入前改成数字。

## 菜单

`Quick > Estimate Equation`。Method 改成 `BINARY - Binary Choice (Logit, Probit, Extreme Value)`。设定式：

```text
y c x1 x2
```

分布选 Logit 或 Probit（正态）。第三种 Extreme value 也叫 Gompit，入门课一般不要求。

> 截图位 `docs/images/ch10-binary-dialog.png` 与 `docs/images/ch10-logit-output.png`。

## 命令

在线帮助：`binary` 的 `d=n` 是 probit，而且是默认；`d=l` 是 logit；`d=x` 是极值分布。`probit` 与 `logit` 两个词是简写。

```text
equation eq_lpm.ls y c x1 x2
equation eq_logit.binary(d=l) y c x1 x2
equation eq_probit.binary y c x1 x2
show eq_logit
```

漏写 `d=l` 得到的是 probit。两种模型的系数不能直接比大小，因为指数下面的方差标准化不同。比符号、比显著性和比概率预测，不要比「1.08 对 0.64 谁的效应大」这种原始系数。

## 输出怎么读

估计是最大似然，不是 OLS。先看收敛。没有 Convergence 一类的成功信息，或迭代次数用尽，系数表不要用。可以在 Options 里增加最大迭代，或换优化方法。7.2 的优化选项名比现行帮助里的 `optmethod=` 少，优先用对话框。

系数表的统计量是 **z**，不是 t。读法仍是系数除以标准误。`x1` 的系数为正，表示指数变大，y=1 的概率变大。它不是「x1 增加 1 单位，概率增加多少」。

概率上的近似（只对 logit，而且只在某一个概率水平附近）：边际效应约为 `系数 × p × (1-p)`。p 用样本平均的拟合概率时，只是一个摘要数字。7.2 有没有菜单一次把平均边际效应算完，没有核实，所以这里明确把它当成手算，不是软件输出的一行。参照页用 Newton 法算了一套 logit 系数供对照，并写了「这不是 EViews」。你的系数应接近截距 −0.24、`x1` 1.09、`x2` −0.68。差到 0.1 以上时，先确认方法是 Logit 不是 Probit，样本是不是 400。

表上还会有：

| 名字 | 含义 |
| --- | --- |
| Log likelihood | 估计出来的对数似然 |
| Avg. log likelihood | 对数似然除以观测数 |
| McFadden R-squared | 1 − lnL / lnL0，lnL0 是只有截距的 logit。它不是 OLS 的 R²，0.2 已经可以不小，不要和 0.9 的线性 R² 比「拟合好坏」 |
| LR statistic | 所有斜率同时为 0 的似然比检验 |
| Prob(LR statistic) | 上面那个检验的 p 值 |
| Obs with Dep=0 / Dep=1 | 实际进入估计的两种结果各有多少。若一边是 0，说明编码错了或被全部丢掉 |

线性概率模型 `eq_lpm` 的系数可以直接当成「概率的变化」，但拟合值可能越界。把它留在作业里当对照，不要当成最终的概率模型。

Wald 仍然可用，编号规则和第 7 章相同：

```text
eq_logit.wald c(2)=0
```

这是「x1 的系数为 0」。

拟合概率：

```text
eq_logit.fit p_logit
```

对象参考的 binary 示例用 `fit` 存放拟合概率。若 7.2 没有 `fit` 这个过程，用方程窗口的 `Proc > Forecast`，在二值模型里它给出的是概率。不要把指数（线性部分）当成概率。

完全分离：若某个 x 很大时 y 几乎全是 1，系数会变得很大，标准误也很大，迭代可能不收敛。这不是多点几次 OK 能修好的。需要换变量或承认样本把两类分得太开。

## 练习

1. 对同一设定估计 logit 和 probit，把 `x1` 的 z 统计量并排列出。符号应当一致。
2. 用 `eq_lpm.forecast` 或电子表格看线性概率的拟合值有没有小于 0 或大于 1。
3. 把 y 改成 2/3 再估计一次，看 Dep=0 和 Dep=1 的个数是不是变成 0。改完把数据恢复。

[上一章](09-panel.md) · [下一章：报错](11-troubleshooting.md)
