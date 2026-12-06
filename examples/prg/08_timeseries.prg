' 第 8 章：单位根、协整、ARIMA、VAR、Granger。
' 先 cd 到 examples\data
' 固定滞后 lag= 的 uroot 写法见 EViews 12 命令参考的示例。
' lagmethod= 在 7.2 是否可用：见 docs/to-verify.md。下面给出注释行供对照。
' coint 的第一个字母是确定性假设，c 表示数据有线性趋势、协整方程有截距无趋势。
' 括号里的整数是命令参考中的滞后个数，不一定等于对话框里的滞后区间。

wfcreate(wf=tsdemo) q 1990q1 2019q4
import ts_quarterly.csv
smpl @all

uroot(adf, const, lag=4) y_rw
uroot(pp, const) y_rw
uroot(adf, trend, lag=4) y_trend
uroot(adf, const, lag=4) y_ar
' uroot(adf, const, lagmethod=sic) y_rw

coint(method=eg) coint_y coint_x
coint(c, 1) coint_y coint_x

equation eq_arima.ls d(arima_y) c ar(1) ma(1)
show eq_arima

var var_demo.ls 1 2 y_ar coint_x
group g_cause y_ar coint_x
g_cause.cause(2)
show var_demo
