# EMA Hourly Continuation — FORT/USDT P20_26

**Symbol:** FORT/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 550 |
| net_profit_factor | 0.2311 |
| net_win_rate | 0.3509 |
| gross_profit_factor | 0.7469 |
| gross_win_rate | 0.4055 |
| sharpe_ratio | -11.9696 |
| sortino_ratio | -5.4140 |
| max_drawdown | 0.9779 |
| cagr | -0.9367 |
| net_avg_win | 15.2259 |
| net_avg_loss | -35.6225 |
| avg_hold_time_bars | 3.7527 |
| exposure | 0.1706 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
