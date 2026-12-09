# EMA Hourly Continuation — BRISE/USDT P89_100

**Symbol:** BRISE/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 246 |
| net_profit_factor | 0.2017 |
| net_win_rate | 0.2764 |
| gross_profit_factor | 0.4232 |
| gross_win_rate | 0.2846 |
| sharpe_ratio | -9.2761 |
| sortino_ratio | -2.9054 |
| max_drawdown | 0.8514 |
| cagr | -0.7514 |
| net_avg_win | 31.6393 |
| net_avg_loss | -59.9185 |
| avg_hold_time_bars | 2.5813 |
| exposure | 0.0529 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
