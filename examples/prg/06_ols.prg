' 第 6 章：OLS，并保存残差。
' 先 cd 到 examples\data
' 系数请与 examples/reference_checks.md 对照，那不是 EViews 截图。

wfopen ols_cross_section.csv
smpl @all
equation eq_wage.ls wage c educ exper female
eq_wage.makeresids resid_wage
eq_wage.forecast wage_hat
show eq_wage
