# EMA Hourly Continuation — BAN/USDT P89_100

**Symbol:** BAN/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 408 |
| net_profit_factor | 0.2442 |
| net_win_rate | 0.3333 |
| gross_profit_factor | 0.6883 |
| gross_win_rate | 0.4118 |
| sharpe_ratio | -11.7825 |
| sortino_ratio | -4.6822 |
| max_drawdown | 0.9703 |
| cagr | -0.9227 |
| net_avg_win | 23.0389 |
| net_avg_loss | -47.1808 |
| avg_hold_time_bars | 3.2083 |
| exposure | 0.1091 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
