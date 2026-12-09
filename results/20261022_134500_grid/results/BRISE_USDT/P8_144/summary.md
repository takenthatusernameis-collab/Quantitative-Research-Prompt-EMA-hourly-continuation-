# EMA Hourly Continuation — BRISE/USDT P8_144

**Symbol:** BRISE/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 467 |
| net_profit_factor | 0.3941 |
| net_win_rate | 0.3576 |
| gross_profit_factor | 0.5645 |
| gross_win_rate | 0.3576 |
| sharpe_ratio | -8.2405 |
| sortino_ratio | -3.4140 |
| max_drawdown | 0.8965 |
| cagr | -0.8005 |
| net_avg_win | 34.6670 |
| net_avg_loss | -48.9669 |
| avg_hold_time_bars | 17.5289 |
| exposure | 0.6822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
