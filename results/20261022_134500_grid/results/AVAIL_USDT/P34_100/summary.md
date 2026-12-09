# EMA Hourly Continuation — AVAIL/USDT P34_100

**Symbol:** AVAIL/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 377 |
| net_profit_factor | 0.3624 |
| net_win_rate | 0.3899 |
| gross_profit_factor | 0.6278 |
| gross_win_rate | 0.4164 |
| sharpe_ratio | -7.5683 |
| sortino_ratio | -2.8099 |
| max_drawdown | 0.8599 |
| cagr | -0.7477 |
| net_avg_win | 32.8025 |
| net_avg_loss | -57.8500 |
| avg_hold_time_bars | 9.4350 |
| exposure | 0.2964 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
