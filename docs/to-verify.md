# 待核实清单

这里只收**还不能当成 7.2 定论**的点。已经在公开文档里对上的命令，写在 [sources.md](sources.md)，不重复列在这里。

核对时请记下 `Help > About EViews` 的版本号。确认之后删掉对应条目，并在章节里改掉标记。

## 菜单和对话框的英文原文

1. **打开 CSV 的菜单名。** 教程把 `File > Open > Foreign Data as Workfile` 和 `File > Import > Import from file` 都写了。EViews 7 的新功能说明强调导入增强了，但没有 7.2 的菜单截图，子菜单英文可能是旧名 `Read Text-Lotus-Excel`。
2. **导入向导各页的标签。** `colhead`、`namepos` 来自 2018 年 EViews 员工在论坛对 EViews 8 用户的说明。7.2 向导是否使用同样的英文，未核对。
3. **新建工作文件对话框的下拉英文。** 教程按长期界面描写：Dated - regular frequency、Unstructured/Undated、Balanced Panel。7.2 的逐字标签未核对。
4. **工作文件工具条有哪些按钮。** 教程不依赖某个按钮一定在工具条上，路径都走菜单。按钮全集未核对。
5. **White 检验复选框的英文。** 命令 `eq1.white(c)` 在 EViews 12 对象参考里表示加入交叉项。对话框里那一行字是否就叫 Include cross terms，未核对。
6. **VIF 表的列名。** 针对 EViews 7 的公开教学说明写的是 Centered VIF。7.2 是否逐字如此，未核对。命令 `eq1.varinf` 见 EViews 12 对象参考；2010-06-29 官方论坛称该诊断自 EViews 7 引入。
7. **Hausman 菜单全称。** 命令 `eq.ranhaus` 至少在 EViews 5.1 的命令参考更新里就有，且只适用于已用随机效应估计的方程。菜单是不是 `View > Fixed/Random Effects Testing > Correlated Random Effects - Hausman Test`，未用 7.2 屏幕核对连字符和用词。
8. **冗余固定效应的菜单英文。** 命令 `eq.fixedtest` 见 EViews 12 对象参考。菜单英文未核对。
9. **VAR 里 Granger 检验的菜单英文。** 组命令 `group.cause(滞后阶)` 见现行在线帮助。VAR 窗口是不是 `View > Lag Structure > Granger Causality/Block Exogeneity Tests`，未核对。
10. **Johansen 对话框是填一个滞后阶，还是填滞后区间。** 命令参考的旧式写法是 `coint(确定性假设, 滞后个数 n)`。对话框若要求 `1 2` 这种区间，和这个整数不是同一种填法。7.2 对话框的字段未核对。
11. **方程 `View > Representations` 的命令怎么拼。** 对象参考的提取文本里 `representation` 与 `representations` 缠在一起，不能判断 7.2 认哪一个。教程只教菜单。
12. **RESET 对话框的英文。** 命令含义已在 EViews 12 对象参考写明：`reset(n)` 的 n 是加入的拟合值幂的个数，`reset(1)` 只加平方项，`reset(2)` 加平方和立方。对话框是不是就叫 Number of fitted terms，未核对。
13. **预测对话框里 Static / Dynamic 的位置。** 命令 `equation.forecast 序列名` 见对象参考。无动态项的 OLS 里两者结果相同。7.2 对话框布局未核对。
14. **Add-ins 菜单从哪一版出现。** 教程不使用它。

## 命令在 7.2 里是否原样接受

15. **`wfopen 某.csv` 会不会把第一行当变量名，无路径时是否找当前目录。** 现行命令参考推荐用 `wfopen` / `import` 读外部文件，示例多是 xls 和已写明的选项。7.2 对仓库里这种带表头的 CSV 未实机运行。
16. **`read` 认不认 `.csv` 扩展名。** EViews 12 命令参考的 `read` 类型表列出了文本、Lotus 和 xls，并说省略 `t=` 时按扩展名判断。csv 是否在 7.2 的判断范围内，未知。
17. **单位根滞后准则的选项名。** EViews 12 命令参考正文写 `lagmethod=sic`，同一节示例仍出现 `infosel=sic`。2016-03-08 官方论坛回复称程序里应使用 `lagmethod=`。7.2 认哪一个，未知。固定滞后 `lag=整数` 的示例在该参考书中写得很明确，教程的可运行命令优先用 `lag=`。
18. **`pagestruct` 的 `freq=d`。** 同一本 EViews 12 命令参考里，`wfcreate` 写明字母 `D` 表示 5 日日度是 EViews 7 **之前**的旧规则；`pagestruct` 的 `freq=d` 却仍注解成 5 日日度。日度数据不要照抄 `freq=d`，用对话框。
19. **`ls` 稳健标准误的选项名。** 7.2 时代的写法是 `ls(h)`（White）和 `ls(n)`（Newey-West）；`cov=white`、`cov=hac` 是 EViews 8 及以后帮助里的写法，7.2 很可能不认，教程正文因此改用 `h`、`n`。待核实两点：新版本是否仍接受 `h`、`n`（按惯例作为旧写法保留，未实机确认）；`covkern`、`covbw` 等核函数细项是否只在新版本有。
20. **`hettest` 与 `white` 是否在 7.2 都能用。** 两者都在 EViews 12 对象参考里。更老的专用命令是 `eq.white` 与 `eq.white(c)`。7.2 若拒绝 `hettest`，改用 `white`。
21. **二值模型稳健标准误的选项名。** 现行 `binary` 帮助把 `h` 标成 legacy，把 `cov=huber` 标成现行写法。7.2 更可能接受 `h`。教程让读者用对话框里的协方差选项，不把 `cov=huber` 写成 7.2 的唯一写法。
22. **7.2 有没有命令可以一次算出 logit 的平均边际效应。** 教程只给出 p(1-p) 乘系数的手算近似，并说明这不是菜单上的一行。
23. **散点图横轴。** EViews 12 命令参考对 `scat x y z` 的说明是 Y 对 X、Z 对 X，即第一个序列在横轴。7.2 未单独复核；若轴相反，以图为准。
24. **信息准则是否除以 n。** 参照脚本按 -2(lnL)/n + 2k/n 计算，这是 EViews 长期和 Stata 对不上的原因。7.2 帮助页上的公式没有打开核对。
25. **`d(x, n, s)` 的参数顺序。** 教程正文使用 `d(x)`、`dlog(x)`、`x(-1)` 和 `x-x(-4)`。两参数季节差分函数未在 7.2 函数表中逐条核对。
26. **随机效应方差公式的默认项。** EViews 12 的 `ls` 把 `rancalc=sa`（Swamy-Arora）写成默认。7.2 对话框打开时是否已选中 Swamy-Arora，未核对。
27. **组的描述统计菜单英文大小写。** 命令 `stats 序列1 序列2` 与 `cor 序列1 序列2` 见 EViews 12 命令参考。菜单是不是 `View > Descriptive Statistics`、相关矩阵是不是 `View > Covariance Analysis`，后者仅有针对 EViews 7 的第三方教学说明，没有官方 7.2 截图。

## 环境和新版本边界

28. **`.prg` 的编码。** 仓库里的程序是 UTF-8。7.2 在中文 Windows 上是否按系统 ANSI（常见为 GBK）读取，未知。命令行是 ASCII；若整份程序报语法错误，用系统记事把文件另存为 ANSI 再运行，或只把命令贴进命令窗口。
29. **中文路径、中文变量名的报错原文。** 建议用英文路径和英文序列名。具体英文报错未收集。
30. **7.2 学生版的限制。** 现行 Student Version Lite（EViews 14 大学版对比页）不能运行程序、不能保存工作文件，复制也只给图像。7.2 那个年代的学生版是否相同，未知。
31. **命令捕获窗口从 8 还是从 9 开始。** EViews 9.5 的 What's New 把它列在相对 EViews 8 的界面变化中；论坛曾说 EViews 9 加入。7.2 没有这个窗口。
32. **方程里的 Automatic ARIMA 设定从哪一版进入菜单。** 序列上的 Automatic ARIMA forecasting 已写在 EViews 9.5 What's New。估计对话框里的自动 ARIMA 规格，起始版本未核对。7.2 请手写 `ar()` 与 `ma()`。
33. **EViews 15。** 2026-12 查阅官网时，产品页已经列出 EViews 15。本手册的差异说明覆盖到公开新功能页能确认的 9–14（以及 13 的窗格界面）。15 相对 14 的菜单变化没有逐项核对。
34. **第 11 章里的报错英文。** `Near singular matrix`、随机效应关于截面数必须大于系数个数的那句，来自长期常见提示和官方论坛引用。其他版本可能少词或多词。标了引号的都应当被当成「你可能看到的句子」，不是 7.2 的逐字保证。

## 本手册故意没有写成定论的功能

这些不是「也许 7.2 就有」，而是公开新功能说明把它们放在 7.2 之后：

- 读取 xlsx：EViews 7 已有。把工作文件**另存为** xlsx：EViews 官方 2016 年博客写明自 EViews 8 加入。
- 命令捕获、MIDAS、ARDL、序列的自动 ARIMA 预测：EViews 9.5 What's New 列为相对 EViews 8 的变化。
- 窗格与标签界面、深色程序窗口：EViews 13 Getting Started 写明是可选的新界面，经典多窗口仍在。入口是 `Options > General Options`，再进入 Environment / Appearance。7.2 没有这组选项。
