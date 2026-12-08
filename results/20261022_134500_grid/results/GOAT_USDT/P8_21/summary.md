# EMA Hourly Continuation — GOAT/USDT P8_21

**Symbol:** GOAT/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 872 |
| net_profit_factor | 0.3983 |
| net_win_rate | 0.4255 |
| gross_profit_factor | 0.7917 |
| gross_win_rate | 0.4450 |
| sharpe_ratio | -11.5200 |
| sortino_ratio | -6.4943 |
| max_drawdown | 0.9888 |
| cagr | -0.9603 |
| net_avg_win | 17.6368 |
| net_avg_loss | -32.7891 |
| avg_hold_time_bars | 3.6021 |
| exposure | 0.2596 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
