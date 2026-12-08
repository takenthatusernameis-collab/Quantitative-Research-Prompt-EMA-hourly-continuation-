# EMA Hourly Continuation — XAVA/USDT P26_89

**Symbol:** XAVA/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 294 |
| net_profit_factor | 0.2936 |
| net_win_rate | 0.3912 |
| gross_profit_factor | 0.6940 |
| gross_win_rate | 0.4150 |
| sharpe_ratio | -7.8495 |
| sortino_ratio | -2.5910 |
| max_drawdown | 0.8488 |
| cagr | -0.7444 |
| net_avg_win | 30.5601 |
| net_avg_loss | -66.8752 |
| avg_hold_time_bars | 13.7449 |
| exposure | 0.3367 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
