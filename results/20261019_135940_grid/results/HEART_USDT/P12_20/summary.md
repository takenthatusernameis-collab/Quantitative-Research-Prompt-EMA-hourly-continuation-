# EMA Hourly Continuation — HEART/USDT P12_20

**Symbol:** HEART/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1164 |
| net_profit_factor | 0.3172 |
| net_win_rate | 0.3703 |
| gross_profit_factor | 0.7429 |
| gross_win_rate | 0.3935 |
| sharpe_ratio | -12.9115 |
| sortino_ratio | -6.3014 |
| max_drawdown | 0.9998 |
| cagr | -0.9640 |
| net_avg_win | 10.7744 |
| net_avg_loss | -19.9746 |
| avg_hold_time_bars | 3.2259 |
| exposure | 0.1707 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
