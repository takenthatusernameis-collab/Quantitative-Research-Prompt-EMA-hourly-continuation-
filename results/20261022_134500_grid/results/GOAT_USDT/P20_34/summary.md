# EMA Hourly Continuation — GOAT/USDT P20_34

**Symbol:** GOAT/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 662 |
| net_profit_factor | 0.3377 |
| net_win_rate | 0.4079 |
| gross_profit_factor | 0.7091 |
| gross_win_rate | 0.4305 |
| sharpe_ratio | -11.1538 |
| sortino_ratio | -5.4610 |
| max_drawdown | 0.9803 |
| cagr | -0.9400 |
| net_avg_win | 18.4945 |
| net_avg_loss | -37.7251 |
| avg_hold_time_bars | 2.9169 |
| exposure | 0.1596 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
