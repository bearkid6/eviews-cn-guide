# 依据从哪里来

教程用自己的话写操作和读结果的方法，不抄官方手册的段落。命令和菜单能核对的，核对来源如下。访问时间是 2026 年 12 月。

| 材料 | 用来确认什么 |
| --- | --- |
| [EViews 12 Command and Programming Reference](https://cdn1.eviews.com/EViews%2012%20Command%20Ref.pdf)（CDN 上的公开 PDF） | `wfcreate` 及频率字母、`D` 在 EViews 7 之前才表示 5 日；`genr`；`import` / `read` / `pagestruct`；`ls` 的设定式、`cov=white`、`cx=f`、`cx=r`、`per=f`、`per=r`、`rancalc`；`coint` 的 a–e 与 `method=eg`；`uroot` 的检验名和 `lag=` 示例；`chow`；`stats`；`cor`；`scat` 的例子（第一个序列在横轴） |
| [EViews 12 Object Reference](https://cdn1.eviews.com/EViews%2012%20Object%20Ref.pdf) | `wald` 用逗号连接联合约束；`white` 与 `hettest`；`auto`；`varinf`；`hist`；`correl` / `correlsq`；`reset(n)` 的含义；`forecast`；`makeresids`；`fixedtest`；`ranhaus` 的对象视图 |
| 现行在线帮助 `help.eviews.com` | `binary` 的 `d=l` / `d=n` / `d=x`；`logit`、`probit` 是 `binary` 的简写；`group.cause`；`var.ls` 的滞后对、常数项默认加入、`noconst`；序列相关 LM 的 `auto` |
| [EViews 13 Getting Started](https://eviews.com/download/EViews%2013%20Getting%20Started.pdf) | 商标句 “EViews is a registered trademark of S&P Global Inc.”；EViews 13 的窗格界面是可选项 |
| EViews 12 Getting Started 的公开 PDF | 更早的商标所有人写作 IHS Global Inc.，用来说明商标主体发生过变更 |
| EViews 7 新功能介绍的公开转载（指向当时的 `eviews.com/EViews7/ev7main.html`） | EViews 7 起可以直接读 Excel 2007 的 xlsx；日度规则和高频率是这一代加入的 |
| EViews 官方博客 *All About Excel*（2016-07-13，ihseviews.blogspot.com） | 读 xlsx 自 EViews 7；**保存** xlsx 自 EViews 8 |
| EViews 9.5 What's New（eviews.com） | 命令捕获、MIDAS、ARDL、序列 Automatic ARIMA forecasting 属于 7.2 之后 |
| EViews 14 大学版页面上的 Student Version Lite 对比表 | 现行 Lite 不能跑程序、不能存工作文件 |
| 官方论坛（forums.eviews.com）员工回复 | 2010-06-29：VIF 自 EViews 7 引入，菜单位于 View > Coefficient Diagnostics。2014-04-13：`hettest(type=white, c)`。2016-03-08：程序中用 `lagmethod=` 而不是 `infosel=` |
| Iain Pardoe，*Applied Regression Modeling* 配套的 EViews 7 说明（2012） | `Quick > Estimate Equation`；VIF 列名 Centered VIF；`View > Covariance Analysis`。这是第三方教学说明，不是手册原文 |

对不上这些材料、或者材料本身是更新版本的，一律写进 [to-verify.md](to-verify.md)。

示例数据没有使用任何受版权保护的年鉴或教材光盘，全部由 `examples/generate_data.py` 合成。
