# EMA Hourly Continuation — NAVX/USDT P26_50

**Symbol:** NAVX/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 526 |
| net_profit_factor | 0.2906 |
| net_win_rate | 0.3422 |
| gross_profit_factor | 0.5372 |
| gross_win_rate | 0.3612 |
| sharpe_ratio | -11.0272 |
| sortino_ratio | -4.8885 |
| max_drawdown | 0.9654 |
| cagr | -0.9102 |
| net_avg_win | 21.9212 |
| net_avg_loss | -39.2415 |
| avg_hold_time_bars | 4.7319 |
| exposure | 0.2074 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
