# 对话框

只列课程会打开的对话框。英文标签若和 7.2 屏幕不一致，以屏幕为准。

## 新建工作文件

`File > New > Workfile`

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Workfile structure type | 工作文件结构类型 | 先选这个，下面的格子才会变 |
| Dated - regular frequency | 规则日期 | 年度、季度、月度 |
| Unstructured / Undated | 非日期 | 截面 |
| Balanced Panel | 平衡面板 | 还要填截面个数 |
| Frequency | 频率 | Annual、Quarterly、Monthly、Weekly、Daily |
| Start date / End date | 起始日期 / 结束日期 | `2000q1` 这种写法可以 |
| Start observation / End observation | 起始观测 / 结束观测 | 非日期时填 1 和 200 |
| Number of cross sections | 截面个数 | 平衡面板 |

频率下拉：

| 英文 | 中文 |
| --- | --- |
| Annual | 年度 |
| Semi-annual | 半年度 |
| Quarterly | 季度 |
| Monthly | 月度 |
| Weekly | 周度 |
| Daily (5 day week) | 日度，周一至周五 |
| Daily (7 day week) | 日度，含周末 |

## 生成序列

`Quick > Generate Series`

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Enter equation | 输入等式 | 例如 `lwage = log(wage)` |
| Sample | 样本 | 默认当前样本。生成前想清楚是不是 `@all` |

## 估计方程

`Quick > Estimate Equation`

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Equation specification | 方程设定 | `wage c educ exper female` |
| Method | 方法 | 见下表 |
| Sample | 样本 | |
| Options | 选项 | 协方差、迭代 |
| Panel Options | 面板选项 | 只有当前页是面板时才能用 |

Method 里课程用得上的：

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| LS - Least Squares (NLS and ARMA) | 最小二乘（含非线性和 ARMA） | 普通回归、带 `ar()` `ma()` 都在这里 |
| BINARY - Binary Choice (Logit, Probit, Extreme Value) | 二值选择 | 第 10 章 |
| ORDERED - Ordered Choice | 有序选择 | 因变量是 1、2、3 等等级时。本教程不展开 |
| CENSORED | 删失 | 例如 Tobit 一类。本教程不展开 |
| COUNT | 计数 | 泊松等。本教程不展开 |

二值选择多出来的分布：

| 英文 | 中文 | 命令 |
| --- | --- | --- |
| Probit | 概率单位，标准正态 | `binary` 或 `binary(d=n)` |
| Logit | 对数单位，Logistic | `binary(d=l)` |
| Extreme value / Gompit | 极值分布 | `binary(d=x)` |

Options 页里和标准误有关的：

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Coefficient covariance matrix | 系数协方差 | |
| Ordinary | 普通 | 经典标准误 |
| White | 怀特 | 异方差稳健，命令选项 `h`（新版本 `cov=white`） |
| HAC (Newey-West) | 异方差自相关一致，纽威–韦斯特 | 命令选项 `n`（新版本 `cov=hac`）。给时间序列 |
| Huber-White | 胡伯–怀特 | 二值模型里的稳健标准误。7.2 的命令选项名见待核实清单 |
| Max iterations | 最大迭代次数 | ARMA 和 logit 不收敛时可以加大 |
| Convergence | 收敛准则 | 一般不用改 |

## 面板选项

| 英文 | 中文 | 命令 |
| --- | --- | --- |
| Cross-section | 截面 | `cx=` |
| Period | 时期 | `per=` |
| None | 无 | 不写或默认 |
| Fixed | 固定效应 | `f` |
| Random | 随机效应 | `r` |
| Weights | 加权 | `wgt=`。入门作业通常选 None |
| Swamy-Arora | 斯瓦米–阿罗拉 | 随机效应方差的默认算法之一，`rancalc=sa` |
| Wansbeek-Kapteyn | 万斯贝克–卡普坦 | `rancalc=wk` |
| Wallace-Hussain | 华莱士–侯赛因 | `rancalc=wh` |

## Wald

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Coefficient restrictions | 系数约束 | `c(2)=0`。多条时对话框里分行，命令里用逗号 |
| Wald Test | 沃尔德检验 | |

## 异方差检验

`View > Residual Diagnostics > Heteroskedasticity Tests`

| 英文 | 中文 | 命令 |
| --- | --- | --- |
| Breusch-Pagan-Godfrey | 布罗施–帕甘–戈弗雷 | `hettest(type=bpg)` |
| Harvey | 哈维 | `type=harvey` |
| Glejser | 格莱泽 | `type=glejser` |
| ARCH | 自回归条件异方差检验 | `type=arch`，另填滞后 |
| White | 怀特 | `white` 或 `hettest(type=white)` |
| Include cross terms | 包含交叉项 | 对应命令里的 `c`。复选框原文待核实 |

## 序列相关 LM

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Lags to include | 包含的滞后阶数 | 命令 `auto(阶数)` 的那个整数 |
| Breusch-Godfrey | 布罗施–戈弗雷 | 这个 LM 的名字 |

## RESET

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Number of fitted terms | 拟合值幂的个数 | 待核实是否就是这串英文。`reset(1)` 只加平方，`reset(2)` 加平方和立方 |

## 单位根

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Test type | 检验类型 | ADF、DFGLS、PP、KPSS、ERS、Ng-Perron |
| Augmented Dickey-Fuller | 增广迪基–富勒 | 原假设：有单位根 |
| Phillips-Perron | 菲利普斯–佩龙 | 原假设：有单位根 |
| KPSS | KPSS | 原假设：平稳。和 ADF 相反 |
| Level / 1st difference / 2nd difference | 水平 / 一阶差分 / 二阶差分 | 对应 `dif=0/1/2` |
| Intercept | 截距 | `const` |
| Trend and intercept | 趋势和截距 | `trend` |
| None | 无确定性项 | `none` |
| Lag length | 滞后长度 | 用户指定或按准则自动选 |
| Schwarz / Akaike / Hannan-Quinn | 施瓦茨 / 赤池 / 汉南–奎因 | 自动选滞后时用 |
| Bandwidth | 带宽 | PP、KPSS 的长期方差 |
| Newey-West / Bartlett / Parzen | 纽威–韦斯特 / 巴特利特 / 帕森 | 核与带宽的选法 |

## 协整

Engle-Granger：

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Engle-Granger | 恩格尔–格兰杰 | `coint(method=eg)` |
| Phillips-Ouliaris | 菲利普斯–乌利亚里斯 | `method=po` |
| Trend specification | 趋势设定 | 默认常数项 `trend=const` |

Johansen 的五条确定性假设，按命令参考的字母而不是按某张截图：

| 字母 | 含义 |
| --- | --- |
| a | 无确定性趋势；协整方程无截距无趋势 |
| b | 无确定性趋势；协整方程有截距无趋势 |
| c | 有线性趋势；协整方程有截距无趋势 |
| d | 有线性趋势；协整方程有截距和趋势 |
| e | 有二次趋势；协整方程有截距和趋势 |

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Lag intervals | 滞后区间 | 对话框可能要填两个数。和命令 `coint(c, 1)` 里的单个整数不要想当然等同 |
| Trace test | 迹检验 | |
| Maximum eigenvalue test | 最大特征根检验 | |
| Hypothesized No. of CE(s) | 原假设中的协整方程个数 | 从 0 开始看 |

## 估计 VAR

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Endogenous variables | 内生变量 | `var.ls` 里滞后区间后面的那些序列 |
| Lag intervals for endogenous | 内生变量的滞后区间 | `1 2` 表示 1 到 2 阶 |
| Exogenous variables | 外生变量 | 常数项默认会加，不必再写 `c` |
| Vector Autoregression | 向量自回归 | |
| Vector Error Correction | 向量误差修正 | 协整之后的模型。教程不给出未核对的 `ec` 命令 |

## 预测

`Proc > Forecast`

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Forecast name | 预测序列名 | 不要和原序列同名 |
| S.E. | 标准误序列 | 可选 |
| Static | 静态 | 用实际的滞后，不是用预测出来的滞后 |
| Dynamic | 动态 | 样本外多步时用得上 |
| Forecast sample | 预测样本 | 可以只覆盖估计样本的一部分 |

无滞后因变量的 OLS，Static 和 Dynamic 应相同。
