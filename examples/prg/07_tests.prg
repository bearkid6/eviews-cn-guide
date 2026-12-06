' 第 7 章：Wald、White、BPG、LM、直方图、VIF。
' 先 cd 到 examples\data
' 截面数据上的 auto 只为演示命令，不要把 DW 解释成时间序列相关。
' 若 7.2 不认识 hettest，把那一行改成注释，White 仍用 eq_wage.white(c)。

wfopen ols_cross_section.csv
smpl @all
equation eq_wage.ls wage c educ exper female
eq_wage.wald c(2)=0
eq_wage.wald c(3)=0, c(4)=0
eq_wage.white(c)
eq_wage.hettest(type=bpg)
eq_wage.auto(2)
eq_wage.hist
eq_wage.varinf
eq_wage.reset(1)

equation eq_het.ls(cov=white) wage_het c educ exper female
eq_het.white(c)

equation eq_col.ls wage c educ exper female educ_m
eq_col.varinf
show eq_col
