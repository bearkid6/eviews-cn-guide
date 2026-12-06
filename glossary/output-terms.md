# 输出表术语

EViews 的表头是英文缩写。下面按「屏幕上的字 → 中文 → 这一格在说什么」来写。定义用课程里够用的说法，不替代帮助文件里的公式页。

## 最小二乘系数表

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Dependent Variable | 被解释变量 | 设定式里的第一个名字 |
| Method: Least Squares | 方法：最小二乘 | |
| Date / Time | 日期时间 | 你这次估计的时刻 |
| Sample | 样本 | 实际使用的区间 |
| Included observations | 进入估计的观测数 | 去掉缺失和样本外之后的 n |
| Variable | 变量 | `C` 是截距 |
| Coefficient | 系数 | |
| Std. Error | 标准误 | 经典 OLS 时按 σ² = SSR/(n−k) |
| t-Statistic | t 统计量 | 系数 / 标准误。原假设是该系数为 0 |
| Prob. | 伴随概率 | 双侧 p 值。不是「系数为真的概率」 |

表的下半部：

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| R-squared | 可决系数 | 1 − SSR/SST。加变量它不会下降 |
| Adjusted R-squared | 调整可决系数 | 惩罚了解释变量个数 |
| S.E. of regression | 回归标准误 | 残差的标准差，分母是 n−k |
| Sum squared resid | 残差平方和 | SSR |
| Log likelihood | 对数似然 | 正态似然，σ² 用 SSR/n |
| F-statistic | F 统计量 | 所有斜率同时为 0 |
| Prob(F-statistic) | F 的伴随概率 | 整体回归的 p 值 |
| Mean dependent var | 被解释变量均值 | 估计样本里的 |
| S.D. dependent var | 被解释变量标准差 | 分母 n−1 的那种 |
| Akaike info criterion | 赤池信息准则 | 屏幕上的数已除以 n。越小越好，且只能在 EViews 同类输出之间比 |
| Schwarz criterion | 施瓦茨准则 | 同样除以 n，惩罚比 AIC 重 |
| Hannan-Quinn criter. | 汉南–奎因准则 | 表头常被截短成 criter. |
| Durbin-Watson stat | 德宾–沃森统计量 | 靠近 2 表示一阶残差相关弱。有滞后因变量时不要用它下结论。截面数据不要解释它 |

使用 White 标准误（`ls(h)`）之后，系数不变，Std. Error、t、Prob. 会变。表头附近会注明协方差是 White。作业里要写你用的是哪一种。

## Wald、LM、异方差检验

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Null Hypothesis | 原假设 | 看清是系数约束、同方差，还是「直到某阶无序列相关」 |
| F-statistic | F 统计量 | 检验回归或约束的 F |
| Chi-square | 卡方 | Wald 和 LM 常同时给 χ² |
| df / Prob. | 自由度 / p 值 | |
| Obs*R-squared | 观测数 × R² | 异方差检验和 BG 检验里，这是 LM 统计量 |
| Scaled explained SS | 缩放后的解释平方和 | White / BPG 输出里的另一列统计量。课程若只要求 LM，读 Obs*R-squared 即可 |
| Test Equation | 检验用的辅助回归 | 可以展开看它把哪些平方项放进去了 |

## 残差直方图

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Skewness | 偏度 | 对称分布接近 0 |
| Kurtosis | 峰度 | 正态大约是 3，不是 0 |
| Jarque-Bera | JB 统计量 | 原假设：正态 |
| Probability | p 值 | JB 的 p 值 |

## 方差膨胀因子

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Centered VIF | 中心化方差膨胀因子 | **看这一列**。没有官方临界值，大于 10 只是教材里的经验提醒 |
| Uncentered VIF | 未中心化方差膨胀因子 | 不要用它判断两个斜率是否共线 |

列名是否逐字如此，见待核实清单。

## 单位根

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Null Hypothesis: ... has a unit root | 原假设：有单位根 | ADF、PP 的原假设 |
| Null Hypothesis: ... is stationary | 原假设：平稳 | KPSS |
| Exogenous | 外生确定性项 | Constant、Constant and linear trend、None |
| Lag Length | 滞后长度 | 自动选择时看它最后用了几阶 |
| t-Statistic | t 统计量 | ADF 的检验统计量。不能用普通回归的 t 临界值 |
| Prob. | p 值 | MacKinnon 一类的单侧 p 值。小则拒绝原假设 |
| Test critical values | 检验临界值 | 1%、5%、10% |
| MacKinnon | 麦金农 | 临界值的近似来源 |

## 协整

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Null hypothesis: Series are not cointegrated | 原假设：不存在协整 | Engle-Granger。拒绝才支持协整 |
| z-statistic / tau-statistic | z 统计量 / tau 统计量 | EG 输出里的两种形式，临界值都不是普通 ADF |
| Hypothesized No. of CE(s) | 假定的协整秩上界 | Johansen，从 None 开始 |
| Trace Statistic | 迹统计量 | |
| Max-Eigen Statistic | 最大特征根统计量 | |
| Critical Value | 临界值 | 默认响应面。另加了外生变量时不要当成精确临界值 |
| Cointegrating equation | 协整方程 | 标准化后的长期关系 |

## VAR / Granger

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Vector Autoregression Estimates | 向量自回归估计 | 每个方程一块系数 |
| Akaike information criterion | 赤池准则 | VAR 的信息准则用来比滞后阶 |
| Granger Causality | 格兰杰因果 | 预测意义，不是日常语言里的因果 |
| Null Hypothesis | 原假设 | 读表头。一般是「某一组滞后系数全为 0」 |
| F-Statistic / Chi-sq | F 或卡方 | |
| df | 自由度 | 和滞后阶、变量个数有关 |
| Block Exogeneity | 块外生性 | VAR 菜单里可能和 Granger 写在一起 |

## 面板

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Cross-section fixed (dummy variables) | 截面固定效应（虚拟变量） | `cx=f` 的表头附近会出现类似句子 |
| Cross-section random | 截面随机效应 | |
| Period fixed | 时期固定效应 | |
| Effects Specification | 效应设定 | |
| Idiosyncratic random | 特质随机项 | 随机效应方差分解里，个体内部的那一部分 |
| Cross-section random | 截面随机项 | 方差分解的另一行，和效应类型同名，看它出现在方差表还是表头 |
| Hausman test | 豪斯曼检验 | 原假设：随机效应与解释变量不相关 |
| Chi-Sq. Statistic | 卡方统计量 | |
| Test Summary | 检验摘要 | 双向随机效应时会有多行 |
| Redundant Fixed Effects | 冗余固定效应 | `fixedtest`。原假设：固定效应联合为 0 |

## 二值选择

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Method: ML - Binary Logit | 最大似然，二值 logit | Probit 会写成 Binary Probit |
| Convergence achieved | 已收敛 | 没有这句话就不要使用系数 |
| Coefficient | 系数 | 作用在指数上，不是概率的增量 |
| z-Statistic | z 统计量 | 系数 / 标准误 |
| McFadden R-squared | 麦克法登可决系数 | 1 − lnL/lnL0。不要和 OLS 的 R² 比 |
| LR statistic | 似然比统计量 | 斜率全为 0 |
| Prob(LR statistic) | 似然比的 p 值 | |
| Obs with Dep=0 | 因变量为 0 的观测数 | |
| Obs with Dep=1 | 因变量为 1 的观测数 | 有一边为 0 说明没有估计成功 |
| Log likelihood | 对数似然 | |
| Avg. log likelihood | 平均对数似然 | 除以 n |
| Restr. log likelihood | 受限对数似然 | 通常是只有截距的模型 |

## 预测评价

若预测样本里同时有实际值，Forecast 可能附带：

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Root Mean Squared Error | 均方根误差 | RMSE |
| Mean Absolute Error | 平均绝对误差 | MAE |
| Mean Abs. Percent Error | 平均绝对百分比误差 | 实际值接近 0 时会很大 |
| Theil Inequality Coefficient | 泰尔不等系数 | 0 到 1 之间，越小越接近 |
| Bias / Variance / Covariance proportion | 偏差 / 方差 / 协方差比例 | 三项加总为 1，用来看误差从哪来 |
