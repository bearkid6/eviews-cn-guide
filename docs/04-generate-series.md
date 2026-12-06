# 第 4 章　生成与变换序列

回归里当然可以直接写 `log(wage)`。先做成新序列，是为了能打开它、画图、看有没有缺失。

程序：[examples/prg/04_generate.prg](../examples/prg/04_generate.prg)。请先按第 3 章导入 `ols_cross_section.csv`。

## 菜单

`Quick > Generate Series`。对话框里写一条赋值，例如：

```text
lwage = log(wage)
```

> 截图位 `docs/images/ch04-generate-series.png`。

Enter 之后工作文件里多出 `lwage`。生成只使用**当前 Sample**。Sample 若是子集，子集以外会是 NA。生成前执行 `smpl @all`。

## 命令

`genr` 与 `series` 都能建数值序列。命令参考把 `genr 名字 = 表达式` 列为生成命令，后文用 `series`，因为它同时说明「这是一条序列」：

```text
smpl @all
series lwage = log(wage)
series exper2 = exper^2
series educ_x_exper = educ * exper
series wage_l1 = wage(-1)
series d_wage = d(wage)
```

乘法必须写 `*`。`2exper` 不是「2 乘 exper」。幂用 `^`。

| 目的 | 表达式 | 说明 |
| --- | --- | --- |
| 自然对数 | `log(wage)` | 也写作 `@log(wage)`。自变量小于等于 0 会失败 |
| 一阶差分 | `d(wage)` | 第一期没有滞后，结果是 NA |
| 对数差分 | `dlog(wage)` | 近似增长率，同样损失首期 |
| 滞后 1 期 | `wage(-1)` | 滞后 2 期是 `wage(-2)` |
| 超前 1 期 | `wage(1)` | 最后一期变成 NA |
| 时间趋势 | `@trend` | 工作文件第一期为 0，往后 1、2、3…… |

季度数据想做「同比」，用 `y - y(-4)` 或 `log(y) - log(y(-4))`，不要依赖你没核对过的季节差分参数。`d(x,n,s)` 的参数顺序见待核实清单，教程不把它写进必做命令。

## 截面数据里的「滞后」不是去年

`ols_cross_section.csv` 是非日期的。`wage(-1)` 表示**上一行**的工资，通常没有经济含义，只是为了让你看见 NA 出现在第一行。时间序列里的滞后，要等第 8 章的季度工作文件才有「上一季」的意思。

## 对数之前先看范围

`log` 只接受正数。工资例子是正的。若你的数据有 0，先想清楚是改成缺失、加一个很小的数，还是根本不该取对数。加一个很小的数会改变结果，作业里要写出来。

在方程设定里写 `log(wage)` 与先 `series lwage = log(wage)` 再回归 `lwage`，用到的样本应当一致（都丢掉非正数）。两种写法选一种，并在作业里写清楚被解释变量是水平还是对数。

## 虚拟变量和交互项

`female` 已经是 0/1。若你只有「男/女」文字，导入后可能变成字符序列（alpha），不能直接放进 `ls`。应在 Excel 里改成 0/1 再导入。

交互项就是乘积：

```text
series female_educ = female * educ
```

回归时写成 `wage c educ exper female female_educ`。这时 `educ` 的系数是女性为 0 时的斜率，`female_educ` 是女性相对于男性的斜率差。这是设定的含义，不是软件额外给你的检验。

## 缺失值

EViews 的数值缺失显示为 `NA`。估计时含有 NA 的那一行会被丢掉，所以系数表上方的 Included observations 可能小于 Range。先 `stats` 看有多少 NA，再决定要不要缩小样本。

[上一章](03-import.md) · [下一章：描述统计与图形](05-descriptive-and-graphs.md)
