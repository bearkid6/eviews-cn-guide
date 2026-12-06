# 命令速查

按用途分类。默认针对 EViews 7.2 就能用的写法；更新版本的选项、以及 7.2 上还没实机确认的选项，见 [待核实清单](../docs/to-verify.md)。一页打印版：[printable.md](printable.md)。

序列名不区分大小写。截距在单方程里必须写 `c`。VAR 默认带常数。

## 工作文件与样本

| 目的 | 命令 |
| --- | --- |
| 非日期，n 期 | `wfcreate(wf=名字) u n` |
| 年度 | `wfcreate(wf=名字) a 起始年 结束年` |
| 季度 | `wfcreate(wf=名字) q 1990q1 2020q4` |
| 月度 | `wfcreate(wf=名字) m 1990m01 2020m12` |
| 平衡面板 | `wfcreate(wf=名字) a 2005 2019 截面个数` |
| 五日 / 七日日度 | `D5` 或 `5`；`D7` 或 `7`。不要用单独的 `D` 表示五日 |
| 全部样本 | `smpl @all` |
| 指定区间 | `smpl 2010 2018` |
| 带条件 | `smpl if educ>=12` |
| 改当前目录 | `cd "D:\evdata"` |
| 按外部文件新建 | `wfopen 文件名` |
| 长表改成面板 | `pagestruct 个体 @date(年份)` |

## 序列

| 目的 | 命令 |
| --- | --- |
| 生成 | `series lwage = log(wage)` |
| 也可用 | `genr lwage = log(wage)` |
| 差分 | `series dy = d(y)` |
| 对数差分 | `series g = dlog(y)` |
| 滞后 / 超前 | `y(-1)`、`y(1)` |
| 同比差 | `y-y(-4)` |
| 趋势 | `@trend` |
| 标准正态随机数 | `series e = nrnd` |
| 描述统计 | `stats y x1 x2` |
| 直方图 | `y.hist` |
| 折线 | `y.line` |
| 相关矩阵 | `cor x1 x2 y` |
| 散点，第一个在横轴 | `scat educ wage` |

## 最小二乘

| 目的 | 命令 |
| --- | --- |
| 估计并命名 | `equation eq1.ls y c x1 x2` |
| White 标准误 | `equation eq1.ls(h) y c x1 x2`（8 及以后也可写 `ls(cov=white)`） |
| HAC 标准误 | `equation eq1.ls(n) y c x1 x2`（8 及以后也可写 `ls(cov=hac)`） |
| 对数因变量 | `equation eq1.ls log(y) c x1` |
| 交互项 | `equation eq1.ls y c x1 x2 x1*x2` |
| 残差序列 | `eq1.makeresids r` |
| 预测 / 拟合 | `eq1.forecast yhat` |
| 打开方程 | `show eq1` |

## 检验

| 目的 | 命令 |
| --- | --- |
| Wald，单条 | `eq1.wald c(2)=0` |
| Wald，联合 | `eq1.wald c(2)=0, c(3)=0` |
| White，不含交叉项 | `eq1.white` |
| White，含交叉项 | `eq1.white(c)` |
| BPG | `eq1.hettest(type=bpg)` |
| 序列相关 LM | `eq1.auto(2)` |
| 残差相关图 | `eq1.correl(12)` |
| 残差平方相关图 | `eq1.correlsq(12)` |
| 残差正态 | `eq1.hist` |
| VIF | `eq1.varinf` |
| RESET，只加拟合值平方 | `eq1.reset(1)` |
| Chow 断点 | `chow 2010q1` |
| Chow 预测 | `chow(f) 2010q1` |

`c(1)` 是设定式里的第一项。写了 `c` 的话，`c(1)` 就是截距。

## 时间序列

| 目的 | 命令 |
| --- | --- |
| ADF，截距，固定 4 阶滞后 | `uroot(adf, const, lag=4) y` |
| ADF，截距加趋势 | `uroot(adf, trend, lag=4) y` |
| ADF，无确定性项 | `uroot(adf, none, lag=2) d(y)` |
| PP | `uroot(pp, const) y` |
| KPSS（原假设为平稳） | `uroot(kpss, const) y` |
| Engle-Granger | `coint(method=eg) y x` |
| Johansen，假设 c，滞后个数 1 | `coint(c, 1) y x` |
| ARIMA 手写 | `equation eqa.ls d(y) c ar(1) ma(1)` |
| VAR，滞后 1 至 2 | `var v1.ls 1 2 y x` |
| VAR 不要常数 | `var v1.ls(noconst) 1 2 y x` |
| 两两 Granger | `group g y x` 然后 `g.cause(2)` |

## 面板

| 目的 | 命令 |
| --- | --- |
| 声明面板 | `pagestruct provid @date(year)` |
| 混合 | `equation eq.ls y c x1 x2` |
| 个体固定 | `equation eq.ls(cx=f) y c x1 x2` |
| 个体随机 | `equation eq.ls(cx=r) y c x1 x2` |
| 双向固定 | `equation eq.ls(cx=f, per=f) y c x1 x2` |
| Hausman（先有随机效应方程） | `eq.ranhaus` |
| 冗余固定效应（先有固定效应方程） | `eq.fixedtest` |

## 二值选择

| 目的 | 命令 |
| --- | --- |
| Logit | `equation eq.binary(d=l) y c x1 x2` |
| Probit | `equation eq.binary y c x1 x2` |
| 极值 / Gompit | `equation eq.binary(d=x) y c x1 x2` |
| 系数是否为 0 | `eq.wald c(2)=0` |
| 拟合概率 | `eq.fit p_hat` |

## 程序文件

注释用英文单引号 `'`，从该符号直到行尾。一个 `.prg` 从上到下执行。`stop` 可以中途停下。
