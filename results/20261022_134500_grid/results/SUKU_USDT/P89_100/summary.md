# EMA Hourly Continuation — SUKU/USDT P89_100

**Symbol:** SUKU/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 554 |
| net_profit_factor | 0.2743 |
| net_win_rate | 0.3664 |
| gross_profit_factor | 0.8149 |
| gross_win_rate | 0.4188 |
| sharpe_ratio | -9.1090 |
| sortino_ratio | -3.0887 |
| max_drawdown | 0.9828 |
| cagr | -0.8009 |
| net_avg_win | 18.2935 |
| net_avg_loss | -38.5755 |
| avg_hold_time_bars | 4.1300 |
| exposure | 0.1040 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
