' 第 9 章：面板。先 cd 到 examples\data
' pagestruct 的写法见 EViews 12 命令参考示例 pagestruct ... @date(...)
' wfopen 这一行若在 7.2 失败，用菜单导入后再从 pagestruct 往下运行。
' 比较斜率时看 x1、x2，不要拿截距去对参照页里的组内估计。

wfopen panel_provinces.csv
pagestruct provid @date(year)
smpl @all
equation eq_pooled.ls y c x1 x2
equation eq_fe.ls(cx=f) y c x1 x2
equation eq_re.ls(cx=r) y c x1 x2
eq_re.ranhaus
eq_fe.fixedtest
show eq_fe
