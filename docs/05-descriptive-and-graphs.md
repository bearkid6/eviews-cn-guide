# 第 5 章　描述统计与图形

回归之前先看：量级对不对、有没有明显的录错、变量之间是不是已经接近一条直线。

程序：[examples/prg/05_describe.prg](../examples/prg/05_describe.prg)

## 描述统计

菜单：打开序列 `wage`，`View > Descriptive Statistics & Tests > Histogram and Stats`。

命令：

```text
stats wage educ exper female
wage.hist
```

`stats` 在命令参考里的示例是 `stats height weight age`：多个序列会按**共同样本**算。某行只要有一个 NA，整行都不进这张表。

直方图视图里除了均值、中位数、最大最小、标准差，还有偏度、峰度和 Jarque-Bera。EViews 直方图上的峰度，正态分布大约是 3，不是已经减去 3 的「超额峰度」。Jarque-Bera 的原假设是正态。截面工资略为偏一点很常见，入门作业里把它当成描述，不要单独因为它拒绝正态就丢掉 OLS。

> 截图位 `docs/images/ch05-histogram.png`。

`female` 的均值应在 0 到 1 之间，它就是女性比例。若均值是 1.5 或 2，说明虚拟变量不是 0/1。

## 相关矩阵

菜单：选中多个序列建成群（按住 Ctrl 点选，然后 `Quick > Show`，或右键打开成 Group），在群窗口里做协方差分析，只要相关、不要协方差。针对 EViews 7 的一份教学说明把这条菜单写成 `View > Covariance Analysis`。7.2 的用词若差一两个词，以你的菜单为准。

命令参考里的交互命令是：

```text
cor educ exper wage female
```

示例 `cor height weight age` 得到的是 Pearson 相关系数。对角线是 1。`educ` 和 `educ_m` 的相关会非常接近 1，这是第 7 章故意留的。

相关高不等于回归系数一定估不出，但提示你不要把「受教育年限」和「受教育月数」同时当成两个独立解释变量。

## 图形

折线：

```text
wage.line
```

散点。命令参考对 `scat x y z` 的说明是：画 Y 对 X、以及 Z 对 X。所以**第一个名字在横轴**：

```text
scat educ wage
```

横轴是受教育年限，纵轴是工资。7.2 若把轴画反了，以图的坐标题为准，并请按 Issue 模板告诉我们。

菜单画散点：把 `educ` 和 `wage` 放进一个群，`View > Graph`，类型选 Scatter，在对话框里指定哪条在横轴。对话框比命令更不容易把轴弄反。

时间序列的图要等数据放进季度工作文件再画。在非日期工作文件里，`wage.line` 只是按行号连线，没有年度含义。

图要留在工作文件里就 Name，或 Freeze。没命名就关掉，图就没了。

## 读这三张表时看什么

- 均值和你对变量的常识是否同一量级。工资若均值是 0.3，多半导成了「万元」或列错了。
- 标准差是否为 0。全程一个常数的序列不能做解释变量，除非你本来就要它当截距，而截距应该用保留字 `c`，不是一条常数序列。
- 最小值为负的变量不能直接 `log`。

[上一章](04-generate-series.md) · [下一章：OLS](06-ols.md)
