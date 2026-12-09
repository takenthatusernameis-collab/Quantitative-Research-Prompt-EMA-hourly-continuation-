# EMA Hourly Continuation — PRCL/USDT P8_20

**Symbol:** PRCL/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 951 |
| net_profit_factor | 0.4818 |
| net_win_rate | 0.3964 |
| gross_profit_factor | 0.8987 |
| gross_win_rate | 0.4196 |
| sharpe_ratio | -12.6038 |
| sortino_ratio | -7.4187 |
| max_drawdown | 0.9934 |
| cagr | -0.9736 |
| net_avg_win | 24.4945 |
| net_avg_loss | -33.3943 |
| avg_hold_time_bars | 2.9401 |
| exposure | 0.2311 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
