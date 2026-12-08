# EMA Hourly Continuation — PNUT/USDT P89_100

**Symbol:** PNUT/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 400 |
| net_profit_factor | 0.2521 |
| net_win_rate | 0.3675 |
| gross_profit_factor | 0.6939 |
| gross_win_rate | 0.4200 |
| sharpe_ratio | -10.7153 |
| sortino_ratio | -4.2098 |
| max_drawdown | 0.9521 |
| cagr | -0.8885 |
| net_avg_win | 21.8268 |
| net_avg_loss | -50.2984 |
| avg_hold_time_bars | 2.5500 |
| exposure | 0.0843 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
