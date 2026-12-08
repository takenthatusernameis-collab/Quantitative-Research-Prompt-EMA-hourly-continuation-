# EMA Hourly Continuation — CHILLGUY/USDT P20_21

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 657 |
| net_profit_factor | 0.2015 |
| net_win_rate | 0.3409 |
| gross_profit_factor | 0.6291 |
| gross_win_rate | 0.4064 |
| sharpe_ratio | -15.1534 |
| sortino_ratio | -7.6561 |
| max_drawdown | 0.9968 |
| cagr | -0.9847 |
| net_avg_win | 11.2261 |
| net_avg_loss | -28.8270 |
| avg_hold_time_bars | 1.9239 |
| exposure | 0.1053 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
