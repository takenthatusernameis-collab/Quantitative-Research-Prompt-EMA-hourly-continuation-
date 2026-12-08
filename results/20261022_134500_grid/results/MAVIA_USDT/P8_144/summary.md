# EMA Hourly Continuation — MAVIA/USDT P8_144

**Symbol:** MAVIA/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 348 |
| net_profit_factor | 0.5869 |
| net_win_rate | 0.4598 |
| gross_profit_factor | 0.8510 |
| gross_win_rate | 0.4684 |
| sharpe_ratio | -3.9867 |
| sortino_ratio | -1.4110 |
| max_drawdown | 0.6257 |
| cagr | -0.4924 |
| net_avg_win | 53.7116 |
| net_avg_loss | -77.8914 |
| avg_hold_time_bars | 24.5920 |
| exposure | 0.7132 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
