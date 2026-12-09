# EMA Hourly Continuation — SWELL/USDT P34_89

**Symbol:** SWELL/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 424 |
| net_profit_factor | 0.5294 |
| net_win_rate | 0.4316 |
| gross_profit_factor | 0.8264 |
| gross_win_rate | 0.4387 |
| sharpe_ratio | -6.1029 |
| sortino_ratio | -2.4040 |
| max_drawdown | 0.8155 |
| cagr | -0.6839 |
| net_avg_win | 48.7800 |
| net_avg_loss | -69.9650 |
| avg_hold_time_bars | 7.0495 |
| exposure | 0.2491 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
