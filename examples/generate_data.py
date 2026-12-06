#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""合成教程用 CSV，并写出普通最小二乘的闭式参照值。

数据是人造的，不是统计年鉴。随机数种子固定，所以同一脚本每次得到同一批数。
参照值用写入 CSV 之后再读回的数字计算，避免四舍五入对不上。

这些参照值不是 EViews 的界面输出。线性模型的系数、经典标准误、R^2
与 EViews 的 LS 结果应当非常接近；末位差异来自舍入。假设检验统计量
（White、ADF 等）的有限样本公式各软件并不完全相同，这里不算那些量。
"""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
SEED = 20261206


def write_csv(path: Path, header: list[str], rows: list[list[object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def read_numeric(path: Path) -> tuple[list[str], dict[str, np.ndarray]]:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        names = list(reader.fieldnames or [])
        cols: dict[str, list[float]] = {name: [] for name in names}
        for row in reader:
            for name in names:
                cols[name].append(float(row[name]))
    return names, {name: np.asarray(vals, dtype=float) for name, vals in cols.items()}


def ols(y: np.ndarray, X: np.ndarray) -> dict[str, object]:
    """含截距列的经典 OLS。对数似然按 sigma^2 = SSR/n 计算，与 EViews LS 的习惯一致。"""
    n, k = X.shape
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    ssr = float(resid @ resid)
    sst = float(((y - y.mean()) ** 2).sum())
    df = n - k
    sigma2_unbiased = ssr / df
    xtx_inv = np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(sigma2_unbiased * xtx_inv))
    tstat = beta / se
    r2 = 1.0 - ssr / sst
    adj = 1.0 - (ssr / df) / (sst / (n - 1))
    k_slopes = k - 1
    msr = ssr / df
    fstat = ((sst - ssr) / k_slopes) / msr
    sigma2_mle = ssr / n
    logl = -0.5 * n * (np.log(2.0 * np.pi) + np.log(sigma2_mle) + 1.0)
    aic = -2.0 * logl / n + 2.0 * k / n
    sc = -2.0 * logl / n + k * np.log(n) / n
    hq = -2.0 * logl / n + 2.0 * k * np.log(np.log(n)) / n
    dw = float(np.sum(np.diff(resid) ** 2) / ssr)
    return {
        "n": n,
        "k": k,
        "beta": beta,
        "se": se,
        "t": tstat,
        "r2": r2,
        "adj": adj,
        "ssr": ssr,
        "ser": float(np.sqrt(sigma2_unbiased)),
        "logl": float(logl),
        "f": float(fstat),
        "aic": float(aic),
        "sc": float(sc),
        "hq": float(hq),
        "dw": dw,
        "ymean": float(y.mean()),
        "ysd": float(y.std(ddof=1)),
    }


def fmt(x: float) -> str:
    return f"{x:.6f}"


def coef_table(names: list[str], fit: dict[str, object]) -> str:
    beta = fit["beta"]
    se = fit["se"]
    tstat = fit["t"]
    lines = [
        "| 变量 | 系数 | 经典标准误 | t |",
        "| --- | ---: | ---: | ---: |",
    ]
    for i, name in enumerate(names):
        lines.append(
            f"| {name} | {fmt(float(beta[i]))} | {fmt(float(se[i]))} | {fmt(float(tstat[i]))} |"
        )
    return "\n".join(lines)


def fit_block(title: str, names: list[str], fit: dict[str, object], note: str) -> str:
    return "\n".join(
        [
            f"### {title}",
            "",
            note,
            "",
            coef_table(names, fit),
            "",
            "| 统计量 | 参照值 |",
            "| --- | ---: |",
            f"| 观测数 n | {fit['n']} |",
            f"| 含截距的参数个数 k | {fit['k']} |",
            f"| R-squared | {fmt(float(fit['r2']))} |",
            f"| Adjusted R-squared | {fmt(float(fit['adj']))} |",
            f"| S.E. of regression | {fmt(float(fit['ser']))} |",
            f"| Sum squared resid | {fmt(float(fit['ssr']))} |",
            f"| Log likelihood | {fmt(float(fit['logl']))} |",
            f"| F-statistic | {fmt(float(fit['f']))} |",
            f"| Mean dependent var | {fmt(float(fit['ymean']))} |",
            f"| S.D. dependent var | {fmt(float(fit['ysd']))} |",
            f"| Akaike info criterion | {fmt(float(fit['aic']))} |",
            f"| Schwarz criterion | {fmt(float(fit['sc']))} |",
            f"| Hannan-Quinn criter. | {fmt(float(fit['hq']))} |",
            f"| Durbin-Watson stat | {fmt(float(fit['dw']))} |",
            "",
        ]
    )


def logit_newton(y: np.ndarray, X: np.ndarray) -> dict[str, object]:
    """Logit 的 Newton 法，仅作数量级参照。EViews 默认也是二阶方法，但实现细节不同。"""
    n, k = X.shape
    beta = np.zeros(k)
    converged = False
    for _ in range(50):
        eta = np.clip(X @ beta, -20, 20)
        p = 1.0 / (1.0 + np.exp(-eta))
        w = p * (1.0 - p)
        grad = X.T @ (y - p)
        hess = X.T @ (X * w[:, None])
        step = np.linalg.solve(hess, grad)
        beta = beta + step
        if np.max(np.abs(step)) < 1e-10:
            converged = True
            break
    eta = np.clip(X @ beta, -20, 20)
    p = 1.0 / (1.0 + np.exp(-eta))
    ll = float(np.sum(y * np.log(p) + (1.0 - y) * np.log(1.0 - p)))
    p0 = float(y.mean())
    ll0 = float(np.sum(y * np.log(p0) + (1.0 - y) * np.log(1.0 - p0)))
    w = p * (1.0 - p)
    cov = np.linalg.inv(X.T @ (X * w[:, None]))
    se = np.sqrt(np.diag(cov))
    return {
        "beta": beta,
        "se": se,
        "z": beta / se,
        "ll": ll,
        "ll0": ll0,
        "mcfadden": 1.0 - ll / ll0,
        "converged": converged,
        "n": n,
        "n1": int(y.sum()),
        "pbar": float(p.mean()),
    }


def quarter_label(i: int) -> str:
    year = 1990 + i // 4
    q = i % 4 + 1
    return f"{year}Q{q}"


def build_cross_section(rng: np.random.Generator) -> None:
    n = 200
    educ = rng.integers(9, 19, size=n).astype(float)
    exper = np.round(rng.uniform(0, 30, size=n), 4)
    female = (rng.random(n) < 0.48).astype(float)
    wage = 800 + 180 * educ + 25 * exper - 200 * female + rng.normal(0, 180, size=n)
    scale = 0.35 + educ / 18.0
    wage_het = 800 + 180 * educ + 25 * exper - 200 * female + rng.normal(0, 1, size=n) * 80 * scale
    educ_m = educ * 12.0 + rng.normal(0, 0.05, size=n)
    rows = []
    for i in range(n):
        rows.append(
            [
                i + 1,
                int(educ[i]),
                f"{exper[i]:.4f}",
                int(female[i]),
                f"{wage[i]:.4f}",
                f"{wage_het[i]:.4f}",
                f"{educ_m[i]:.4f}",
            ]
        )
    write_csv(
        DATA / "ols_cross_section.csv",
        ["obsid", "educ", "exper", "female", "wage", "wage_het", "educ_m"],
        rows,
    )


def build_time_series(rng: np.random.Generator) -> None:
    t_len = 120
    rw_innov = rng.normal(0, 1, size=t_len)
    y_rw = np.cumsum(rw_innov)
    t = np.arange(t_len, dtype=float)
    y_trend = 2.0 + 0.05 * t + rng.normal(0, 1, size=t_len)
    y_ar = np.zeros(t_len)
    shock = rng.normal(0, 1, size=t_len)
    for i in range(1, t_len):
        y_ar[i] = 0.6 * y_ar[i - 1] + shock[i]
    x = np.cumsum(rng.normal(0, 1, size=t_len))
    u = np.zeros(t_len)
    u_shock = rng.normal(0, 0.5, size=t_len)
    for i in range(1, t_len):
        u[i] = 0.3 * u[i - 1] + u_shock[i]
    coint_y = 1.5 + 0.7 * x + u
    # ARIMA(1,1,1): diff = 0.5*diff_lag + e + 0.4*e_lag
    e = rng.normal(0, 1, size=t_len)
    dy = np.zeros(t_len)
    for i in range(1, t_len):
        dy[i] = 0.5 * dy[i - 1] + e[i] + 0.4 * e[i - 1]
    arima = np.cumsum(dy)
    rows = []
    for i in range(t_len):
        rows.append(
            [
                quarter_label(i),
                f"{y_rw[i]:.6f}",
                f"{y_trend[i]:.6f}",
                f"{y_ar[i]:.6f}",
                f"{x[i]:.6f}",
                f"{coint_y[i]:.6f}",
                f"{arima[i]:.6f}",
            ]
        )
    write_csv(
        DATA / "ts_quarterly.csv",
        ["qtr", "y_rw", "y_trend", "y_ar", "coint_x", "coint_y", "arima_y"],
        rows,
    )


def build_panel(rng: np.random.Generator) -> None:
    n_id, t_len = 20, 15
    alpha = rng.normal(0, 1, size=n_id)
    rows = []
    for i in range(n_id):
        for year in range(2005, 2020):
            x1 = alpha[i] + rng.normal(0, 1)
            x2 = rng.normal(0, 1)
            y = alpha[i] + 0.6 * x1 + 0.3 * x2 + rng.normal(0, 1)
            rows.append([i + 1, year, f"{y:.6f}", f"{x1:.6f}", f"{x2:.6f}"])
    write_csv(DATA / "panel_provinces.csv", ["provid", "year", "y", "x1", "x2"], rows)


def build_binary(rng: np.random.Generator) -> None:
    n = 400
    x1 = rng.normal(0, 1, size=n)
    x2 = rng.normal(0, 1, size=n)
    u = np.clip(rng.random(n), 1e-6, 1 - 1e-6)
    eps = np.log(u / (1.0 - u))
    index = -0.2 + 1.1 * x1 - 0.6 * x2 + eps
    y = (index > 0).astype(int)
    rows = []
    for i in range(n):
        rows.append([i + 1, f"{x1[i]:.6f}", f"{x2[i]:.6f}", int(y[i])])
    write_csv(DATA / "binary_choice.csv", ["obsid", "x1", "x2", "y"], rows)


def reference_markdown() -> str:
    _, cross = read_numeric(DATA / "ols_cross_section.csv")
    y = cross["wage"]
    X = np.column_stack([np.ones(len(y)), cross["educ"], cross["exper"], cross["female"]])
    fit_wage = ols(y, X)
    yh = cross["wage_het"]
    fit_het = ols(yh, X)
    Xc = np.column_stack([X, cross["educ_m"]])
    fit_collinear = ols(y, Xc)

    _, panel = read_numeric(DATA / "panel_provinces.csv")
    yp = panel["y"]
    Xp = np.column_stack([np.ones(len(yp)), panel["x1"], panel["x2"]])
    fit_pooled = ols(yp, Xp)
    ids = panel["provid"]
    def demean(v: np.ndarray) -> np.ndarray:
        out = np.empty_like(v)
        for g in np.unique(ids):
            m = ids == g
            out[m] = v[m] - v[m].mean()
        return out

    yd = demean(yp)
    Xd = np.column_stack([demean(panel["x1"]), demean(panel["x2"])])
    # 组内估计不含截距。下面补一个 0 截距列，只为复用表格函数时标明「无截距」。
    fit_fe_raw = ols(yd, Xd)
    fe_names_beta = fit_fe_raw["beta"]

    _, binary = read_numeric(DATA / "binary_choice.csv")
    yb = binary["y"]
    Xb = np.column_stack([np.ones(len(yb)), binary["x1"], binary["x2"]])
    logit = logit_newton(yb, Xb)

    parts = [
        "# 参照计算（不是 EViews 输出）",
        "",
        "本页由 `examples/generate_data.py` 生成。数字来自**已经写入 CSV 的数**，",
        "按普通最小二乘闭式解（截面、混合）或组内去心（固定效应）计算。",
        "",
        "用它来核对：文件有没有导错、方程有没有写错变量。它不是软件截图，",
        "也不能当作「标准答案输出」交作业。EViews 的系数应与下表非常接近，",
        "最后一位可能因舍入不同。",
        "",
        "信息准则按 EViews 长期使用的「除以样本量 n」形式计算：",
        "AIC = -2(lnL)/n + 2k/n，SC 与 HQ 同样先除以 n。",
        "这和 Stata 报告的 -2lnL+2k 不是同一个数。对数似然使用 σ² = SSR/n。",
        "7.2 帮助里的公式排版若有出入，以软件 Help 为准，并记入 [待核实清单](../docs/to-verify.md)。",
        "",
        "## 数据是怎么造的",
        "",
        "种子 `20261206`。重新生成：在 `examples/` 下运行 `python3 generate_data.py`。",
        "",
        "- `ols_cross_section.csv`：200 行截面。真实工资方程（造数时、四舍五入之前）是",
        "  `wage = 800 + 180*educ + 25*exper - 200*female + 正态误差`。",
        "  `wage_het` 用同一条件均值，但误差标准差随 `educ` 变大。",
        "  `educ_m` 几乎等于 `educ*12`，用来把方差膨胀因子做大。",
        "- `ts_quarterly.csv`：1990Q1 到 2019Q4，共 120 行，**文件顺序就是时间顺序**。",
        "  `y_rw` 是随机游走；`y_trend` 是带线性趋势的平稳序列；`y_ar` 是系数 0.6 的平稳 AR(1)；",
        "  `coint_x` 是随机游走，`coint_y = 1.5 + 0.7*coint_x + 平稳误差`；",
        "  `arima_y` 的一阶差分是 ARMA(1,1)，AR 系数 0.5、MA 系数 0.4。",
        "- `panel_provinces.csv`：20 个截面、2005–2019 年。个体效应进入 `x1`，",
        "  所以固定效应更合适。斜率的造数真值是 x1 为 0.6、x2 为 0.3。",
        "- `binary_choice.csv`：400 行。潜变量用标准 Logistic 误差，",
        "  指数为 `-0.2 + 1.1*x1 - 0.6*x2`。因变量只有 0 和 1。",
        "",
        "这些真值是总体参数。有限样本里的估计值会偏离它们，偏离本身是正常的。",
        "",
        "## 工资方程 `wage c educ exper female`",
        "",
        fit_block(
            "经典 OLS",
            ["截距 C", "educ", "exper", "female"],
            fit_wage,
            "对应第 6 章。EViews 设定式：`wage c educ exper female`。",
        ),
        fit_block(
            "异方差版本 `wage_het c educ exper female`",
            ["截距 C", "educ", "exper", "female"],
            fit_het,
            "对应第 7 章。系数仍可用 OLS 读，经典标准误不再可靠。本表的标准误是经典标准误，不是 White 标准误。",
        ),
        fit_block(
            "故意接近共线 `wage c educ exper female educ_m`",
            ["截距 C", "educ", "exper", "female", "educ_m"],
            fit_collinear,
            "对应多重共线性一节。`educ` 与 `educ_m` 的标准误会明显变大。不要用这张表的 t 值下结论。",
        ),
        "## 面板",
        "",
        fit_block(
            "混合 OLS `y c x1 x2`（没有固定效应）",
            ["截距 C", "x1", "x2"],
            fit_pooled,
            "个体效应和 `x1` 相关，所以这一列系数不是第 9 章要的固定效应结果。",
        ),
        "### 个体固定效应的组内估计",
        "",
        "每个个体减去自己的时间均值，再对去心后的 `x1`、`x2` 做无截距最小二乘。",
        "EViews 的 `ls(cx=f)` 还会报告个体效应和一套常数处理，截距一项不必与下表比较。",
        "**请比较 x1、x2 的系数。**",
        "",
        "| 变量 | 组内系数 |",
        "| --- | ---: |",
        f"| x1 | {fmt(float(fe_names_beta[0]))} |",
        f"| x2 | {fmt(float(fe_names_beta[1]))} |",
        "",
        "造数时的斜率是 0.6 和 0.3。Hausman 检验的卡方值这里没有计算，请在 EViews 里做。",
        "",
        "## Logit 参照",
        "",
        "下面是本脚本用 Newton 法算的 logit，**不是** EViews 的 `binary` 输出。",
        f"是否收敛：{logit['converged']}。观测数 {logit['n']}，其中 y=1 有 {logit['n1']} 个。",
        "平均拟合概率约 "
        f"{fmt(float(logit['pbar']))}。"
        "EViews 的系数应接近下表，但标准误是否做了自由度修正、优化器路径是否相同，都可能导致末位差别。",
        "",
        "| 变量 | 系数 | 标准误 | z |",
        "| --- | ---: | ---: | ---: |",
    ]
    for name, b, s, z in zip(
        ["截距 C", "x1", "x2"], logit["beta"], logit["se"], logit["z"]
    ):
        parts.append(f"| {name} | {fmt(float(b))} | {fmt(float(s))} | {fmt(float(z))} |")
    parts.extend(
        [
            "",
            f"对数似然 {fmt(float(logit['ll']))}，只有截距的对数似然 {fmt(float(logit['ll0']))}，",
            f"McFadden R² = {fmt(float(logit['mcfadden']))}。",
            "",
            "在样本平均拟合概率处，x1 对概率的近似边际效应约为系数乘以 p(1-p)。",
            "这是手算近似，不是 EViews 菜单里的某一行。",
            "",
        ]
    )
    return "\n".join(parts) + "\n"


def main() -> None:
    rng = np.random.default_rng(SEED)
    build_cross_section(rng)
    build_time_series(rng)
    build_panel(rng)
    build_binary(rng)
    text = reference_markdown()
    (ROOT / "reference_checks.md").write_text(text, encoding="utf-8")
    print("wrote", DATA)
    print("wrote", ROOT / "reference_checks.md")


if __name__ == "__main__":
    main()
