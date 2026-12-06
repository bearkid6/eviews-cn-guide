' 五分钟 OLS。先在命令窗口执行：
'   cd "你的路径\examples\data"
' 本文件是 UTF-8。若 7.2 读中文注释失败，只复制下面四行 ASCII 命令。
' wfopen 读此 CSV 是否在 7.2 一次成功：见 docs/to-verify.md

wfopen ols_cross_section.csv
smpl @all
equation eq_wage.ls wage c educ exper female
show eq_wage
