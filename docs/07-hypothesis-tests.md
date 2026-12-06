# 第 7 章　假设检验

这一章都从第 6 章的方程 `eq_wage` 出发。原假设怎么写、统计量在输出的哪一行，比背临界值重要。

程序：[examples/prg/07_tests.prg](../examples/prg/07_tests.prg)

菜单都在**方程窗口**里，不在主窗口的 Quick 里。先双击 `eq_wage`。

## Wald：系数约束

要检验「受教育年限的系数为 0」，也就是 `c(2)=0`。

菜单：`View > Coefficient Diagnostics > Wald Test`。对话框里写：

```text
c(2)=0
```

两条一起检验时，菜单里通常一行写一条。命令里用逗号，这是对象参考的写法：

```text
eq_wage.wald c(2)=0
eq_wage.wald c(3)=0, c(4)=0
```

第二条的原假设是：工龄和性别的系数同时为 0。输出是 χ² 和 F 两种形式，各自有 p 值。入门课里，和整体回归的 F 同样读：p 值很小就在该水平上拒绝原假设。

约束必须用 `c(1)`、`c(2)` 这种编号，编号顺序等于设定式从左到右，**包含截距**。你若重新估计时把变量顺序换了，编号会变。非线性约束也可以写，例如 `c(2)=c(3)*2`，对象参考里有 `c(2)=c(3)*c(4)` 这种例子。

> 截图位 `docs/images/ch07-wald.png`。

Wald 用的是你这次估计的协方差。若下面的异方差检验已经拒绝，而你仍用经典标准误做 Wald，约束检验和 t 检验一样不可靠。先改用 `ls(h)`（新版本写 `ls(cov=white)`）再做 Wald。

## 异方差：White 和 BPG

经典标准误假设方差恒定。方差若随 `educ` 变大，系数往往还能用，t 值不能用。

`wage_het` 就是按这个思路造的：条件均值仍是那条直线，误差标准差随受教育年限变大。请另估：

```text
equation eq_het.ls wage_het c educ exper female
```

菜单：`View > Residual Diagnostics > Heteroskedasticity Tests`。类型选 White，需要交叉项时勾上对话框里的那一项。7.2 上那个复选框的英文见待核实清单。

命令有两条，对象参考都收录了。更老、更专的是 `white`：

```text
eq_het.white
eq_het.white(c)
```

不带 `c` 时，White 检验的辅助回归里有原变量和它们的平方，**不含**交叉乘积。`c` 把非冗余的交叉项也放进去。解释变量一多，交叉项会把自由度吃光，辅助回归甚至做不成。三个解释变量的例子可以带 `c`。

一般形式是 `hettest`。类型包括 BPG（默认）、Harvey、Glejser、ARCH、White。官方论坛给出的带交叉项的 White 是 `hettest(type=white, c)`：

```text
eq_het.hettest(type=white, c)
eq_het.hettest(type=bpg)
```

Breusch-Pagan-Godfrey 把残差平方对**原来的解释变量**做辅助回归。7.2 若不认识 `hettest`，White 仍用 `eq_het.white(c)`，BPG 改走菜单。

输出里看两行：

- **F-statistic**：辅助回归里那些新变量联合为 0 的 F。
- **Obs\*R-squared**：观测数乘辅助回归的 R²，这是 LM 统计量，渐近 χ²。

原假设是同方差。p 值很小则拒绝。拒绝之后，系数可以仍报告 OLS 的那一组，标准误改成：

```text
equation eq_het_w.ls(h) wage_het c educ exper female
```

White 标准误和 White **检验**不是一步。检验回答「要不要怀疑经典标准误」，`ls(h)` 回答「换成不容易被异方差带偏的标准误」。

> 截图位 `docs/images/ch07-white.png`。

## 序列相关：DW 和 LM

Durbin-Watson 已经印在 OLS 表的底部，不用另做菜单。它针对的是误差的一阶相关，大约 2 表示一阶上没什么相关。它**没有**印出现成的 p 值，临界值还取决于样本量和解释变量个数。解释变量里若有因变量滞后，DW 不宜用来下结论。

更通用的是 Breusch-Godfrey LM。菜单：`View > Residual Diagnostics > Serial Correlation LM Test`，填写滞后阶。命令：

```text
eq_wage.auto(2)
```

`auto` 后面的整数是要检验的最高阶。原假设是直到这一阶都没有序列相关。输出同样给 F 和 Obs\*R-squared，后者是 LM。

在工资这个**截面**文件上跑 `auto`，只是为了看见对话框。行与行之间没有时间，拒绝或接受都不要写进「存在自相关」的结论。真正要解释 LM 时，用第 8 章的季度序列。

残差的相关图：`View > Residual Diagnostics > Correlogram - Q-statistics`。命令是 `eq_wage.correl(12)`，12 是最高滞后。平方残差用 `correlsq`，用来看方差是否还带着 ARCH 的影子。

正态：`View > Residual Diagnostics > Histogram - Normality Test`，或 `eq_wage.hist`。Jarque-Bera 的原假设是正态。

## 多重共线

菜单：`View > Coefficient Diagnostics > Variance Inflation Factors`。命令：

```text
equation eq_col.ls wage c educ exper female educ_m
eq_col.varinf
```

`varinf` 在对象参考里就是这个视图。论坛说明该诊断自 EViews 7 引入，所以 7.2 应当有。列名请看 **Centered VIF**（中心化以后的方差膨胀因子）。未中心化的那一列把截距的尺度也卷进去，不要用它判断「两个斜率是否共线」。

没有软件给定的临界值。教材常把中心化 VIF 大于 10 当提醒，这只是经验。`educ` 和 `educ_m` 的 VIF 会很大，系数的标准误也会比第 6 章大得多。参照页有这张「坏回归」的经典标准误，用来对照「标准误膨胀」，不是用来报告成你的主要结果。

相关矩阵 `cor educ educ_m` 会接近 1，但 VIF 看的是某个解释变量对其余解释变量的回归，比两两相关多走一步。

手算某一个变量的 VIF，不依赖 `varinf` 视图：把 `educ` 对其余解释变量回归，VIF = 1/(1−R²)。

```text
equation eq_aux.ls educ c exper female educ_m
scalar vif_educ = 1/(1-eq_aux.@r2)
show vif_educ
```

`@r2` 是方程的数据成员，命令参考在介绍数据成员时用它举例。若 7.2 不认识这个成员，就从 `eq_aux` 的输出表上把 R-squared 抄下来手算。

虚拟变量陷阱是完全共线：同时放入「女性」「男性」和截距，会得到 Near singular matrix。解决办法是去掉一个虚拟变量，或去掉截距。通常保留截距、只放 `female`。

> 截图位 `docs/images/ch07-vif.png`。

## 函数形式和断点（选做）

Ramsey RESET：`View > Stability Diagnostics > Ramsey RESET Test`。

```text
eq_wage.reset(1)
```

对象参考写明 n 是加入的拟合值幂的个数。`reset(1)` 只把拟合值的平方放进辅助回归，`reset(2)` 放入平方和立方。原假设是没有这些幂次所代表的设定误差。它不能告诉你「应该改成哪一种函数」，只是提醒线性设定可能不够。

Chow 断点要有时间或一个你指定的观测位置，截面工资例子不合适。命令形式是先估计，再 `chow 断点`。预测检验加选项 `f`：

```text
chow 2010q1
chow(f) 2010q1
```

这是命令参考里的写法，用在时间序列方程上。多个断点用空格分开。

## 做完之后作业里写什么

按这个顺序写，比堆表清爽：

1. 估计式和样本区间、观测数。
2. 系数、你选用的标准误（经典或 White）、p 值。
3. 若做了 White 或 BPG：原假设、用的是哪一种、p 值、因此标准误改没改。
4. 时间序列才写 DW 或 LM。截面数据写一句「未做序列相关推断」。
5. 若几个解释变量是倍数关系，报告 VIF 或说明你删掉了哪一个。

[上一章](06-ols.md) · [下一章：时间序列](08-time-series.md)
