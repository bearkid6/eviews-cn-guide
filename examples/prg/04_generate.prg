' 第 4 章：在工资数据上生成序列。
' 先 cd 到 examples\data

wfopen ols_cross_section.csv
smpl @all
series lwage = log(wage)
series exper2 = exper^2
series educ_x_exper = educ * exper
series wage_l1 = wage(-1)
series d_wage = d(wage)
show lwage
