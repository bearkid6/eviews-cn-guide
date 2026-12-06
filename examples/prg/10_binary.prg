' 第 10 章：线性概率、Logit、Probit。
' 先 cd 到 examples\data
' binary 默认是 probit（d=n）。Logit 必须写 d=l。

wfopen binary_choice.csv
smpl @all
equation eq_lpm.ls y c x1 x2
equation eq_logit.binary(d=l) y c x1 x2
equation eq_probit.binary y c x1 x2
eq_logit.wald c(2)=0
show eq_logit
