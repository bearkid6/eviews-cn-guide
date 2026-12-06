# 参照计算（不是 EViews 输出）

本页由 `examples/generate_data.py` 生成。数字来自**已经写入 CSV 的数**，
按普通最小二乘闭式解（截面、混合）或组内去心（固定效应）计算。

用它来核对：文件有没有导错、方程有没有写错变量。它不是软件截图，
也不能当作「标准答案输出」交作业。EViews 的系数应与下表非常接近，
最后一位可能因舍入不同。

信息准则按 EViews 长期使用的「除以样本量 n」形式计算：
AIC = -2(lnL)/n + 2k/n，SC 与 HQ 同样先除以 n。
这和 Stata 报告的 -2lnL+2k 不是同一个数。对数似然使用 σ² = SSR/n。
7.2 帮助里的公式排版若有出入，以软件 Help 为准，并记入 [待核实清单](../docs/to-verify.md)。

## 数据是怎么造的

种子 `20261206`。重新生成：在 `examples/` 下运行 `python3 generate_data.py`。

- `ols_cross_section.csv`：200 行截面。真实工资方程（造数时、四舍五入之前）是
  `wage = 800 + 180*educ + 25*exper - 200*female + 正态误差`。
  `wage_het` 用同一条件均值，但误差标准差随 `educ` 变大。
  `educ_m` 几乎等于 `educ*12`，用来把方差膨胀因子做大。
- `ts_quarterly.csv`：1990Q1 到 2019Q4，共 120 行，**文件顺序就是时间顺序**。
  `y_rw` 是随机游走；`y_trend` 是带线性趋势的平稳序列；`y_ar` 是系数 0.6 的平稳 AR(1)；
  `coint_x` 是随机游走，`coint_y = 1.5 + 0.7*coint_x + 平稳误差`；
  `arima_y` 的一阶差分是 ARMA(1,1)，AR 系数 0.5、MA 系数 0.4。
- `panel_provinces.csv`：20 个截面、2005–2019 年。个体效应进入 `x1`，
  所以固定效应更合适。斜率的造数真值是 x1 为 0.6、x2 为 0.3。
- `binary_choice.csv`：400 行。潜变量用标准 Logistic 误差，
  指数为 `-0.2 + 1.1*x1 - 0.6*x2`。因变量只有 0 和 1。

这些真值是总体参数。有限样本里的估计值会偏离它们，偏离本身是正常的。

## 工资方程 `wage c educ exper female`

### 经典 OLS

对应第 6 章。EViews 设定式：`wage c educ exper female`。

| 变量 | 系数 | 经典标准误 | t |
| --- | ---: | ---: | ---: |
| 截距 C | 635.916599 | 57.215220 | 11.114466 |
| educ | 188.291635 | 3.766031 | 49.997371 |
| exper | 25.230429 | 1.251444 | 20.161049 |
| female | -130.023238 | 21.708892 | -5.989400 |

| 统计量 | 参照值 |
| --- | ---: |
| 观测数 n | 200 |
| 含截距的参数个数 k | 4 |
| R-squared | 0.936945 |
| Adjusted R-squared | 0.935979 |
| S.E. of regression | 152.628193 |
| Sum squared resid | 4565891.600650 |
| Log likelihood | -1287.368407 |
| F-statistic | 970.791490 |
| Mean dependent var | 3475.750661 |
| S.D. dependent var | 603.218832 |
| Akaike info criterion | 12.913684 |
| Schwarz criterion | 12.979650 |
| Hannan-Quinn criter. | 12.940380 |
| Durbin-Watson stat | 1.972852 |

### 异方差版本 `wage_het c educ exper female`

对应第 7 章。系数仍可用 OLS 读，经典标准误不再可靠。本表的标准误是经典标准误，不是 White 标准误。

| 变量 | 系数 | 经典标准误 | t |
| --- | ---: | ---: | ---: |
| 截距 C | 774.337004 | 31.204910 | 24.814589 |
| educ | 180.216202 | 2.053975 | 87.740199 |
| exper | 26.498225 | 0.682532 | 38.823431 |
| female | -214.032043 | 11.839927 | -18.077142 |

| 统计量 | 参照值 |
| --- | ---: |
| 观测数 n | 200 |
| 含截距的参数个数 k | 4 |
| R-squared | 0.979771 |
| Adjusted R-squared | 0.979461 |
| S.E. of regression | 83.242693 |
| Sum squared resid | 1358151.810664 |
| Log likelihood | -1166.119507 |
| F-statistic | 3164.341054 |
| Mean dependent var | 3484.475179 |
| S.D. dependent var | 580.844099 |
| Akaike info criterion | 11.701195 |
| Schwarz criterion | 11.767161 |
| Hannan-Quinn criter. | 11.727891 |
| Durbin-Watson stat | 2.010199 |

### 故意接近共线 `wage c educ exper female educ_m`

对应多重共线性一节。`educ` 与 `educ_m` 的标准误会明显变大。不要用这张表的 t 值下结论。

| 变量 | 系数 | 经典标准误 | t |
| --- | ---: | ---: | ---: |
| 截距 C | 638.487173 | 57.230567 | 11.156401 |
| educ | 3131.292589 | 2665.010553 | 1.174964 |
| exper | 25.296109 | 1.252157 | 20.202020 |
| female | -130.953224 | 21.713083 | -6.031074 |
| educ_m | -245.269181 | 222.101289 | -1.104312 |

| 统计量 | 参照值 |
| --- | ---: |
| 观测数 n | 200 |
| 含截距的参数个数 k | 5 |
| R-squared | 0.937336 |
| Adjusted R-squared | 0.936051 |
| S.E. of regression | 152.542799 |
| Sum squared resid | 4537514.551885 |
| Log likelihood | -1286.744966 |
| F-statistic | 729.213905 |
| Mean dependent var | 3475.750661 |
| S.D. dependent var | 603.218832 |
| Akaike info criterion | 12.917450 |
| Schwarz criterion | 12.999908 |
| Hannan-Quinn criter. | 12.950819 |
| Durbin-Watson stat | 1.964537 |

## 面板

### 混合 OLS `y c x1 x2`（没有固定效应）

个体效应和 `x1` 相关，所以这一列系数不是第 9 章要的固定效应结果。

| 变量 | 系数 | 经典标准误 | t |
| --- | ---: | ---: | ---: |
| 截距 C | 0.183039 | 0.065932 | 2.776188 |
| x1 | 0.948336 | 0.053472 | 17.735314 |
| x2 | 0.391380 | 0.064291 | 6.087678 |

| 统计量 | 参照值 |
| --- | ---: |
| 观测数 n | 300 |
| 含截距的参数个数 k | 3 |
| R-squared | 0.552004 |
| Adjusted R-squared | 0.548988 |
| S.E. of regression | 1.110838 |
| Sum squared resid | 366.486222 |
| Log likelihood | -455.708328 |
| F-statistic | 182.976442 |
| Mean dependent var | 0.400087 |
| S.D. dependent var | 1.654079 |
| Akaike info criterion | 3.058056 |
| Schwarz criterion | 3.095093 |
| Hannan-Quinn criter. | 3.072878 |
| Durbin-Watson stat | 1.775765 |

### 个体固定效应的组内估计

每个个体减去自己的时间均值，再对去心后的 `x1`、`x2` 做无截距最小二乘。
EViews 的 `ls(cx=f)` 还会报告个体效应和一套常数处理，截距一项不必与下表比较。
**请比较 x1、x2 的系数。**

| 变量 | 组内系数 |
| --- | ---: |
| x1 | 0.631678 |
| x2 | 0.422221 |

造数时的斜率是 0.6 和 0.3。Hausman 检验的卡方值这里没有计算，请在 EViews 里做。

## Logit 参照

下面是本脚本用 Newton 法算的 logit，**不是** EViews 的 `binary` 输出。
是否收敛：True。观测数 400，其中 y=1 有 182 个。
平均拟合概率约 0.455000。EViews 的系数应接近下表，但标准误是否做了自由度修正、优化器路径是否相同，都可能导致末位差别。

| 变量 | 系数 | 标准误 | z |
| --- | ---: | ---: | ---: |
| 截距 C | -0.243904 | 0.117571 | -2.074526 |
| x1 | 1.086360 | 0.138179 | 7.861955 |
| x2 | -0.680370 | 0.123044 | -5.529469 |

对数似然 -217.911246，只有截距的对数似然 -275.636678，
McFadden R² = 0.209426。

在样本平均拟合概率处，x1 对概率的近似边际效应约为系数乘以 p(1-p)。
这是手算近似，不是 EViews 菜单里的某一行。

