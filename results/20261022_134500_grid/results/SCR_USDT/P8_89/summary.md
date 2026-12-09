# EMA Hourly Continuation — SCR/USDT P8_89

**Symbol:** SCR/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 409 |
| net_profit_factor | 0.6164 |
| net_win_rate | 0.4866 |
| gross_profit_factor | 1.0215 |
| gross_win_rate | 0.5086 |
| sharpe_ratio | -4.0124 |
| sortino_ratio | -1.5341 |
| max_drawdown | 0.6653 |
| cagr | -0.5284 |
| net_avg_win | 51.9177 |
| net_avg_loss | -79.8108 |
| avg_hold_time_bars | 18.1858 |
| exposure | 0.6198 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
