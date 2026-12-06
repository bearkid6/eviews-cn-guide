# 命令速查（打印）

浏览器打开本页，打印选 A4、窄边距、缩放约 80%。完整说明和菜单在 [commands.md](commands.md)。

单方程截距要写 `c`。VAR 默认有常数。`c(1)` 是设定式第一项。

## 数据

```text
wfcreate(wf=cs) u 200
wfcreate(wf=a) a 2000 2024
wfcreate(wf=q) q 1990q1 2019q4
wfcreate(wf=m) m 2000m01 2024m12
smpl @all
smpl 2010q1 2018q4
cd "D:\evdata"
wfopen data.csv
pagestruct id @date(year)
```

## 变换与描述

```text
series ly = log(y)
series dy = d(y)
series gy = dlog(y)
series y1 = y(-1)
stats y x1 x2
cor x1 x2 y
y.hist
y.line
scat x y
```

`scat` 的第一个序列在横轴。`log` 要求正数。

## 回归与检验

```text
equation eq.ls y c x1 x2
equation eq.ls(cov=white) y c x1 x2
eq.makeresids r
eq.forecast yhat
eq.wald c(2)=0, c(3)=0
eq.white(c)
eq.hettest(type=bpg)
eq.auto(2)
eq.hist
eq.varinf
eq.reset(1)
```

## 时间序列、面板、二值

```text
uroot(adf, const, lag=4) y
uroot(adf, trend, lag=4) y
uroot(pp, const) y
coint(method=eg) y x
coint(c, 1) y x
equation eqa.ls d(y) c ar(1) ma(1)
var v.ls 1 2 y x
group g y x
g.cause(2)
equation eqf.ls(cx=f) y c x1
equation eqr.ls(cx=r) y c x1
eqr.ranhaus
equation eql.binary(d=l) y c x1 x2
equation eqp.binary y c x1 x2
```

ADF/PP 的原假设是有单位根。KPSS 的原假设是平稳：`uroot(kpss, const) y`。Hausman 必须接在随机效应方程后面。Logit 一定要 `d=l`，否则是 Probit。
