# EMA Hourly Continuation — AVAIL/USDT P12_200

**Symbol:** AVAIL/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 273 |
| net_profit_factor | 0.4310 |
| net_win_rate | 0.3846 |
| gross_profit_factor | 0.5949 |
| gross_win_rate | 0.3919 |
| sharpe_ratio | -5.3688 |
| sortino_ratio | -1.6893 |
| max_drawdown | 0.7283 |
| cagr | -0.5523 |
| net_avg_win | 48.1353 |
| net_avg_loss | -69.8078 |
| avg_hold_time_bars | 30.5165 |
| exposure | 0.6943 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
