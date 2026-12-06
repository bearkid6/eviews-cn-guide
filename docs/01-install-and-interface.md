# 第 1 章　安装与界面

本章只帮你确认「打开的就是 EViews，而且知道命令打在哪里」。估计从第 6 章开始。

## 软件从哪里来

用学校机房已经装好的 EViews，或学校购买的正版，或 EViews 官网提供的 University Edition / Student Version Lite。下载页在 <https://www.eviews.com/>。本仓库不提供安装包。

现行 Student Version Lite 的限制写在 EViews 14 的大学版对比页上：不能运行 `.prg`，不能保存工作文件，观测规模也有上限。本仓库的例子都不大（最大 400 行），读入一般没问题，但 Lite 上请只走菜单，做完及时把结果抄下来或截图。7.2 年代的学生版是不是同一套限制，见 [待核实清单](to-verify.md)。

安装向导的按钮文字随安装包年份变化。装完后用 `Help > About EViews` 看版本号。本手册以 **7.2** 为主。

## 主窗口上你只要认识三块

1. **菜单栏**：File、Edit、Object、View、Proc、Quick、Options、Window、Help。7.2 之后可能多出 Add-ins，教程不用它。
2. **命令行**：菜单下面的窄条。把命令打在这里，回车执行。上下箭头可以翻出刚打过的命令。
3. **工作区**：工作文件、方程、图都在这里打开。

> 截图位 `docs/images/ch01-main-window.png`：要能看见菜单和命令行。要求见 [images/README.md](images/README.md)。

EViews 13 起可以改成窗格加标签的界面，经典的多窗口方式仍然保留。开关在 `Options > General Options` 里的 Environment / Appearance，勾选 Use panes and tabs。7.2 没有这项。深色背景也是 13 的程序窗口选项，不是 7.2 的功能。

命令和序列名不区分大小写。`wage` 和 `WAGE` 是同一个序列。

## 工作文件窗口

工作文件是装数据的容器，扩展名一般是 `.wf1`。窗口上沿有两行字：

- **Range**：这个工作文件能装下的全部日期或观测号。
- **Sample**：当前命令和估计实际使用的那一段。

两行经常不一样。有人估计完发现观测数少了一大截，多半是 Sample 还停在上一次的子集，不是数据丢了。双击 Sample，或在命令行输入：

```text
smpl @all
```

可以把样本恢复成整个 Range。

> 截图位 `docs/images/ch01-workfile-window.png`：Range 和 Sample 都要入画。

窗口左上角的 View、Proc 会跟着「你正在看的对象」改变。工作文件的 Proc 和方程的 Proc 不是同一份菜单。后文写「方程窗口的 View」时，指的是先双击打开那个方程。

## 对象要命名才会留下来

序列、方程、图都是对象。用命令 `equation eq_wage.ls ...` 这种写法时，名字 `eq_wage` 会留在工作文件里。

如果从菜单做出一个还没命名的方程，关掉窗口时，未命名对象会被删掉。这是命令参考里对 `close` 的说明：关掉已命名对象只是关窗口，关掉未命名对象等于删除。需要留下时，点窗口上的 **Name**，取一个英文名。

**Freeze** 把当前这张表或图做成一份不再跟着重估而改变的副本，适合贴进作业。命令形式是 `freeze(副本名) 对象.视图`，例如程序里用过的 `freeze(g_line) wage.line` 这一类。

## 两种做法，后文每一章都有

- **菜单**：适合第一次，也能用在不能跑程序的 Student Version Lite。
- **命令**：适合写进作业附录，换一组数据时只改名字。

7.2 没有「把刚才的菜单点击翻译成命令」的捕获窗口。那个窗口是 EViews 8/9 一代才有的，见 [版本说明](to-verify.md)。用 9 及以后的版本时，可以打开捕获窗口对照本手册的命令，这是核对菜单和命令是否同一件事的好办法。

## 一个马上能试的命令

新建一个 30 期的非日期工作文件，并生成一列标准正态随机数：

```text
wfcreate(wf=playground) u 30
series noise = nrnd
show noise
```

`nrnd` 在命令参考的示例里用来生成标准正态序列。关掉 `playground` 时可以不保存。正式数据从第 2 章的频率和第 3 章的导入开始。

## 本章菜单中文

完整对照在 [主菜单](../glossary/menus.md)。这里先记这几个：

| 英文 | 中文 |
| --- | --- |
| File | 文件 |
| Quick | 快捷 |
| Help > About EViews | 关于，版本号在这里 |
| Sample | 当前样本 |
| Name | 给对象命名 |
| Freeze | 冻结当前视图 |

[下一章：工作文件](02-workfile.md)
