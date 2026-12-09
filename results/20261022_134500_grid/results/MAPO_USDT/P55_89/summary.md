# EMA Hourly Continuation — MAPO/USDT P55_89

**Symbol:** MAPO/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 300 |
| net_profit_factor | 0.1913 |
| net_win_rate | 0.2967 |
| gross_profit_factor | 0.5960 |
| gross_win_rate | 0.3167 |
| sharpe_ratio | -11.1533 |
| sortino_ratio | -3.8659 |
| max_drawdown | 0.9440 |
| cagr | -0.8761 |
| net_avg_win | 25.0643 |
| net_avg_loss | -55.2534 |
| avg_hold_time_bars | 6.2700 |
| exposure | 0.1568 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
