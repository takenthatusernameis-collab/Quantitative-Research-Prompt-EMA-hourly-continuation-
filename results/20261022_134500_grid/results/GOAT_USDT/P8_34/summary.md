# EMA Hourly Continuation — GOAT/USDT P8_34

**Symbol:** GOAT/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 741 |
| net_profit_factor | 0.4929 |
| net_win_rate | 0.4453 |
| gross_profit_factor | 0.8790 |
| gross_win_rate | 0.4642 |
| sharpe_ratio | -8.6316 |
| sortino_ratio | -4.4590 |
| max_drawdown | 0.9555 |
| cagr | -0.8886 |
| net_avg_win | 28.0386 |
| net_avg_loss | -45.6696 |
| avg_hold_time_bars | 5.9312 |
| exposure | 0.3633 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
