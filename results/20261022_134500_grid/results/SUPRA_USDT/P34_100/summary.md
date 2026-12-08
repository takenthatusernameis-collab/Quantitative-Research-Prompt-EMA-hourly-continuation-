# EMA Hourly Continuation — SUPRA/USDT P34_100

**Symbol:** SUPRA/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 460 |
| net_profit_factor | 0.4724 |
| net_win_rate | 0.4043 |
| gross_profit_factor | 0.6811 |
| gross_win_rate | 0.4065 |
| sharpe_ratio | -6.9139 |
| sortino_ratio | -2.8062 |
| max_drawdown | 0.8510 |
| cagr | -0.7459 |
| net_avg_win | 40.7740 |
| net_avg_loss | -58.5879 |
| avg_hold_time_bars | 5.6957 |
| exposure | 0.2183 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
