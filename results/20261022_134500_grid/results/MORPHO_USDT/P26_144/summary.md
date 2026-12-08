# EMA Hourly Continuation — MORPHO/USDT P26_144

**Symbol:** MORPHO/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.5210 |
| net_win_rate | 0.4477 |
| gross_profit_factor | 0.7964 |
| gross_win_rate | 0.4542 |
| sharpe_ratio | -4.4284 |
| sortino_ratio | -1.4805 |
| max_drawdown | 0.6337 |
| cagr | -0.5051 |
| net_avg_win | 49.1058 |
| net_avg_loss | -76.3991 |
| avg_hold_time_bars | 15.2680 |
| exposure | 0.3893 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
