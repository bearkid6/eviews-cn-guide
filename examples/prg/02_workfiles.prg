' 第 2 章：几种工作文件。每条 wfcreate 都会新建一个已命名的工作文件。
' 不需要 CSV。频率字母见 EViews 12 命令参考中的 wfcreate。

wfcreate(wf=demo_u) u 200
wfcreate(wf=demo_a) a 2000 2024
wfcreate(wf=demo_q) q 2000q1 2024q4
wfcreate(wf=demo_m) m 2000m01 2024m12
wfcreate(wf=demo_panel) a 2005 2019 20
