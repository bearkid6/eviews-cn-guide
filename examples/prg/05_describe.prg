' 第 5 章：描述统计和相关矩阵。
' 先 cd 到 examples\data
' stats 与 cor 的写法见 EViews 12 命令参考。

wfopen ols_cross_section.csv
smpl @all
stats wage educ exper female
cor educ exper wage female
wage.hist
scat educ wage
