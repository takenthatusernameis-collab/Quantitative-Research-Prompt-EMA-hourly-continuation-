# EMA Hourly Continuation — SWELL/USDT P8_20

**Symbol:** SWELL/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 828 |
| net_profit_factor | 0.4163 |
| net_win_rate | 0.3841 |
| gross_profit_factor | 0.8227 |
| gross_win_rate | 0.3998 |
| sharpe_ratio | -12.3476 |
| sortino_ratio | -6.8065 |
| max_drawdown | 0.9899 |
| cagr | -0.9645 |
| net_avg_win | 22.1997 |
| net_avg_loss | -33.2477 |
| avg_hold_time_bars | 3.9565 |
| exposure | 0.2730 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
