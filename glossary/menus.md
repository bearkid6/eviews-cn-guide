# 菜单与对象

路径里的 `>` 表示下一级。View 和 Proc 随当前窗口变化：工作文件、序列、方程各有一份。

## 主菜单

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| File | 文件 | 新建、打开、保存、导入 |
| Edit | 编辑 | 撤销、复制、粘贴、删除 |
| Object | 对象 | 新建对象、命名、复制、删除、冻结输出 |
| View | 视图 | 当前窗口能看的表和图。换对象就换内容 |
| Proc | 过程 | 对当前对象做的动作，例如重新估计、生成残差 |
| Quick | 快捷 | 生成序列、估计方程、估计 VAR，不必先选中对象 |
| Options | 选项 | 字体、默认图形、是否自动更新 |
| Add-ins | 插件 | 7.2 是否有这项见待核实清单。教程不用 |
| Window | 窗口 | 层叠、平铺、在已打开的窗口之间切换 |
| Help | 帮助 | 帮助主题、关于、注册 |

### File

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| New | 新建 | 下级选 Workfile 建工作文件，选 Program 建程序 |
| Open | 打开 | 打开 `.wf1` 或程序。外部数据也可能在这里 |
| Open > Foreign Data as Workfile | 把外部数据打开成工作文件 | 7.2 是否就是这串英文，见待核实清单 |
| Save / Save As | 保存 / 另存为 | 工作文件是 `.wf1` |
| Import | 导入 | 把数据读进**已经打开**的工作文件 |
| Export | 导出 | 写到 Excel 或文本。7.2 另存 xlsx 不一定可用 |
| Print / Print Setup | 打印 / 打印设置 | |
| Close | 关闭 | 关当前窗口 |
| Exit | 退出 | 退出整个 EViews |

### Edit

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Undo | 撤销 | 不是所有操作都能撤销 |
| Cut / Copy / Paste | 剪切 / 复制 / 粘贴 | 电子表格和命令行都能用 |
| Delete | 删除 | 在电子表格里删的是格子，不是整个序列 |
| Find | 查找 | 在程序或长输出里找字 |

### Object

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| New Object | 新建对象 | 选 Series、Equation、Group、Graph 等 |
| Copy Object | 复制对象 | |
| Name | 命名 | 未命名对象关掉即丢失 |
| Delete | 删除 | 从工作文件里去掉 |
| Freeze Output | 冻结输出 | 把当前视图做成静态表或图 |

### Quick

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Generate Series | 生成序列 | 等价于 `genr` / `series` |
| Sample | 样本 | 改当前 Sample，不是改 Range |
| Show | 显示 | 输入名字，打开序列、群或方程 |
| Graph | 图形 | 直接画图 |
| Empty Group | 空群 | 先建一个空的 Group 再往里放序列 |
| Series Statistics | 序列统计 | 直方图、相关图、单位根 |
| Group Statistics | 群统计 | 描述统计、相关 |
| Estimate Equation | 估计方程 | 本手册最常用的入口 |
| Estimate VAR | 估计向量自回归 | 第 8 章 |

### Options

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| General Options | 一般选项 | 字体、窗口行为 |
| Graphics Defaults | 图形默认 | |
| Window and Font Options | 窗口与字体 | 投影时可以把字号加大 |
| EViews Auto-Update from Web | 从网站自动更新 | 需要网络和写权限。机房电脑可能被关掉 |

### Window

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Cascade | 层叠 | |
| Tile | 平铺 | |
| Close All | 全部关闭 | 未命名对象会被删掉 |
| Close All Objects | 关闭全部对象 | 工作文件还在 |

### Help

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| EViews Help Topics | 帮助主题 | 装软件时带的帮助 |
| Quick Help Reference | 快速帮助 | 跳到某类题目 |
| About EViews | 关于 | **版本号在这里** |
| EViews Registration | 注册 | 序列号相关，不要把内容贴到 Issue |
| EViews Update | 检查更新 | 新版本更常见。7.2 也可能在 Help 或 Options 里 |

## 工作文件窗口

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Range | 范围 | 工作文件能容纳的全部观测 |
| Sample | 样本 | 当前计算使用的子集 |
| Filter | 筛选 | 只显示名字匹配的对象 |
| View | 视图 | 例如按描述查看工作文件 |
| Proc | 过程 | 含 Structure/Resize Current Page，用来改成面板 |
| Save / Save As | 保存 | |
| Name | 命名 | 给未命名工作文件起名 |
| Freeze | 冻结 | |
| Print | 打印 | |
| Delete | 删除 | 先点中对象 |
| Genr | 生成 | 工具条上的生成按钮。没有这个按钮就用 Quick |
| Show | 显示 | |
| Fetch / Store | 取出 / 存入 | 和数据库交换序列。课程数据用导入即可 |
| Details | 详细信息 | 显示对象的描述和修改时间 |

`Proc > Structure/Resize Current Page`：改变频率、起止日期，或设成面板。

## 对象类型

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Series | 序列 | 一列数，随时间或截面排开 |
| Alpha | 字符序列 | 文字，不能直接当回归变量 |
| Group | 群 | 若干序列的集合，用来一起做统计或协整 |
| Equation | 方程 | 一次估计的设定和结果 |
| Graph | 图形 | |
| Table | 表 | Freeze 之后常见 |
| Var | 向量自回归 | 注意不是「方差」，也不是某一个变量 |
| Scalar | 标量 | 单个数，例如手算的 VIF |
| Coef | 系数向量 | 内置的 `C` 就是一个 Coef |
| Matrix | 矩阵 | |
| Model | 模型 | 由方程组成，用来求解 |
| Pool | 池 | 旧式面板对象。新的做法是面板结构的工作文件 |
| System | 系统 | 多方程 |
| Sample | 样本对象 | 可以保存一条样本规则 |
| Page | 页 | 一个工作文件里可以有多页，频率可以不同 |

内置名字 `C` 是系数向量，`RESID` 是最近一次估计的残差。不要用它们当数据名。

## 序列窗口的 View

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Spreadsheet | 电子表格 | 看每一个数 |
| Graph | 图形 | 下级有 Line、Bar 等 |
| Descriptive Statistics & Tests | 描述统计与检验 | |
| Histogram and Stats | 直方图和统计量 | `series.hist` |
| Correlogram | 相关图 | 自相关和偏自相关 |
| Unit Root Test | 单位根检验 | 第 8 章 |
| Variance Ratio Test | 方差比 | 随机游走的另一类检验，本教程不展开 |
| Distribution | 分布图 | |

`Proc` 里和课程有关的主要是生成新序列、做季节调整（新版本更全）。频率转换在序列的过程里，做之前先确认目标工作文件的频率。

## 方程窗口的 View

估计完默认是 Estimation Output。

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Representations | 设定的文字形式 | 用来核对变量顺序 |
| Estimation Output | 估计输出 | 系数表 |
| Actual, Fitted, Residual | 实际值、拟合值、残差 | |
| ARMA Structure | ARMA 结构 | 只有写了 ar/ma 才有意义 |
| Covariance Matrix | 系数协方差矩阵 | |
| Coefficient Diagnostics | 系数诊断 | Wald、VIF、置信区间等 |
| Wald Test | 沃尔德检验 | |
| Variance Inflation Factors | 方差膨胀因子 | `varinf` |
| Residual Diagnostics | 残差诊断 | |
| Correlogram - Q-statistics | 残差相关图 | `correl` |
| Correlogram Squared Residuals | 残差平方的相关图 | `correlsq` |
| Histogram - Normality Test | 直方图与正态检验 | `hist` |
| Serial Correlation LM Test | 序列相关 LM 检验 | `auto` |
| Heteroskedasticity Tests | 异方差检验 | `white` / `hettest` |
| Stability Diagnostics | 稳定性诊断 | |
| Ramsey RESET Test | RESET 检验 | `reset` |
| Chow Breakpoint Test | 邹断点检验 | `chow` |
| Chow Forecast Test | 邹预测检验 | `chow(f)` |
| Fixed/Random Effects Testing | 固定/随机效应检验 | 只有面板方程才有 |
| Correlated Random Effects - Hausman Test | 豪斯曼检验 | `ranhaus`，且方程须为随机效应 |

方程的 Proc：

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Specify/Estimate | 设定/估计 | 改设定后重估 |
| Forecast | 预测 | `forecast` |
| Make Residual Series | 生成残差序列 | `makeresids` |
| Make Regressor Group | 把解释变量做成群 | |
| Make Model | 做成模型对象 | |

## 群窗口

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| Descriptive Statistics | 描述统计 | 共同样本或分样本 |
| Covariance Analysis | 协方差分析 | 可只勾相关 |
| Correlations | 相关系数 | 命令 `cor` |
| Unit Root Test | 单位根 | 在面板或一组序列上会变成面板单位根 |
| Cointegration Test | 协整检验 | Engle-Granger 或 Johansen |
| Granger Causality | 格兰杰因果 | `cause` |

群的 Granger 菜单英文可能就叫 Granger Causality。VAR 对象里的那一项用词更长，见待核实清单。

## 常见按钮

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| OK | 确定 | |
| Cancel | 取消 | |
| Yes / No | 是 / 否 | |
| Name | 命名 | |
| Freeze | 冻结 | |
| Print | 打印 | |
| Estimate | 估计 | 有的对话框用 OK 开始估计 |
| Run | 运行 | 在程序窗口 |
| Stop | 停止 | 长估计时出现 |
