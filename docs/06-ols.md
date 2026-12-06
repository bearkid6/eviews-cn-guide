# 第 6 章　OLS 回归与结果解读

用工资例子做一次最小二乘。设定是：

```text
wage = β0 + β1 educ + β2 exper + β3 female + u
```

在 EViews 里截距不自动加入，必须写 `c`。

程序：[examples/prg/06_ols.prg](../examples/prg/06_ols.prg)

数据造出来时的总体参数是 800、180、25、−200，再加上随机误差。你要核对的不是这四个真值，而是 [参照计算](../examples/reference_checks.md) 里对**同一 CSV** 做的普通最小二乘。那一页不是 EViews 截图。系数应当非常接近，最后一位可以不同。

## 菜单

1. 导入 `ols_cross_section.csv`，`smpl @all`。
2. `Quick > Estimate Equation`。
3. Equation specification 填：

```text
wage c educ exper female
```

4. Method 保持 `LS - Least Squares (NLS and ARMA)`。
5. Sample 保持当前样本。点 OK。

> 截图位 `docs/images/ch06-estimate-dialog.png` 与 `docs/images/ch06-ols-output.png`。

点方程窗口的 Name，取名 `eq_wage`，否则关掉就没了。

## 命令

```text
smpl @all
equation eq_wage.ls wage c educ exper female
show eq_wage
```

`equation 名字.ls` 会建立并估计一个方程对象。只打 `ls wage c educ exper female` 也会估计，但对象可能未命名。

参照页上，这次数据的系数大约是：截距 635.92，`educ` 188.29，`exper` 25.23，`female` −130.02，R² 约 0.937。你的 EViews 若差到小数点后第一位，先检查是不是样本不是 200、是不是少写了 `c`、是不是把 `wage_het` 当成了 `wage`。

## 设定式还有哪些合法写法

命令参考说明：因变量在前，后面是解释变量；可以用函数；滞后会自动缩短样本。

```text
equation eq_log.ls log(wage) c educ exper female
equation eq_x.ls wage c educ exper female educ*exper
```

`log(wage)` 写在设定式里时，EViews 先变换再回归。交互项写 `educ*exper`。

不要写 `wage c educ exper female educ_m`，除非你正在做第 7 章的共线演示。`educ_m` 几乎是受教育月数。

没有截距的回归（过原点）就是故意不写 `c`。工资方程没有理由过原点。漏写 `c` 是最常见的作业错误之一。

## 系数表的每一列

屏幕上的英文和中文对照、以及「这一格是什么」，集中在 [输出术语](../glossary/output-terms.md)。这里用工资方程说人话。

变量顺序就是 `c(1)`、`c(2)`……的顺序：`c(1)` 截距，`c(2)` 是 `educ`，`c(3)` 是 `exper`，`c(4)` 是 `female`。第 7 章的 Wald 检验用的就是这组编号。

在这张线性表里，`educ` 的系数表示：工龄和性别不变时，受教育年限多 1 年，工资的**拟合均值**大约多 188 元。这是样本回归的条件均值描述，不是「多读一年一定多挣 188 元」的因果结论。数据是人造的，更不能拿去谈真实劳动市场。

`female` 为 1 相对于为 0，在受教育年限和工龄相同的时候，拟合工资大约低 130 元。造数时放进去的是 −200，样本估计偏离真值是正常的，作业报告估计值。

`t` 是系数除以标准误。`Prob.` 是双侧 p 值：在「该系数真的为 0」且经典假设成立时，看到这么大的 `|t|` 的概率。它不是「这个系数等于真值的概率」。

表下半部：

| 屏幕上的名字 | 你怎么用 |
| --- | --- |
| R-squared | 拟合值解释了工资样本方差的比例。本例大约 0.94。解释变量加得越多它越不会下降，所以不要单独靠它选模型 |
| Adjusted R-squared | 对解释变量个数做了惩罚的可决系数 |
| S.E. of regression | 残差标准差，用的是除以 n−k 的那个。单位与工资相同，大约 153 元 |
| Sum squared resid | 残差平方和 |
| Log likelihood | 正态误差下的对数似然，其中 σ² 用 SSR/n，不是用无偏方差 |
| F-statistic | 所有斜率同时为 0 的检验。只有截距的模型和当前模型比。p 值在 `Prob(F-statistic)` |
| Mean / S.D. dependent var | 被解释变量在估计样本里的均值和标准差 |
| Akaike / Schwarz / Hannan-Quinn | 信息准则，**屏幕上的数已经除以 n**。只能和同一次 EViews 输出互比谁小。不要和 Stata 的 AIC 比大小 |
| Durbin-Watson stat | 残差一阶相关的描述。截面数据没有时间顺序，这个数可以和参照页对上，但不要解释成「自相关不严重」 |

Included observations 应是 200。若是 199 或 180，打开 Sample。

## 残差和拟合值

```text
eq_wage.makeresids resid_wage
eq_wage.forecast wage_hat
```

`makeresids` 把残差存成序列。估计之后，内置序列 `RESID` 也会被最近一次估计覆盖，所以作业里要留下残差时，用 `makeresids` 起一个新名字。

`forecast` 在对象参考里是预测。这个方程没有滞后因变量，样本又停在估计样本内，得到的就是样本内拟合值。名字不要用 `wage`，否则会覆盖原始数据。

菜单：方程窗口 `Proc > Make Residual Series`，以及 `Proc > Forecast`。Static 和 Dynamic 的对话框位置见待核实清单；没有动态项时两者应当一样。

## 稳健标准误先认识一下

异方差的检验在第 7 章。若你已经决定报告 White 标准误，估计时写：

```text
equation eq_w.ls(h) wage c educ exper female
```

系数与普通 OLS 相同，变的是标准误、t 和 p 值。菜单在估计对话框的 Options 页，协方差矩阵选 White。HAC（Newey-West）用 `ls(n)`，那是给时间序列准备的，这一章的截面例子不要用。

`h`、`n` 是 7.2 的写法。EViews 8 及以后的帮助改写成 `cov=white`、`cov=hac`，同学用新版本时会看到这种写法，意思一样。

## 练习

1. 把因变量换成 `log(wage)`，用同一组解释变量再估一次。系数的单位变成了对数点，不能再跟 188 这个数比。
2. 故意漏掉 `c`，看 R² 和系数变成什么样，然后改回来。
3. 把 Sample 改成 `smpl if female=1`，观测数应约为一半。做完执行 `smpl @all`。

[上一章](05-descriptive-and-graphs.md) · [下一章：假设检验](07-hypothesis-tests.md)
