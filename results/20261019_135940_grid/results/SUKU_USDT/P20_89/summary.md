# EMA Hourly Continuation — SUKU/USDT P20_89

**Symbol:** SUKU/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 697 |
| net_profit_factor | 0.5614 |
| net_win_rate | 0.4347 |
| gross_profit_factor | 0.9188 |
| gross_win_rate | 0.4462 |
| sharpe_ratio | -5.5575 |
| sortino_ratio | -2.0601 |
| max_drawdown | 0.9208 |
| cagr | -0.6308 |
| net_avg_win | 38.7831 |
| net_avg_loss | -53.1280 |
| avg_hold_time_bars | 11.6571 |
| exposure | 0.3693 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
