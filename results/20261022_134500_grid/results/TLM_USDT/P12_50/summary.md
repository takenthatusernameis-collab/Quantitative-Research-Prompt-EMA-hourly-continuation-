# EMA Hourly Continuation — TLM/USDT P12_50

**Symbol:** TLM/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 587 |
| net_profit_factor | 0.4270 |
| net_win_rate | 0.4072 |
| gross_profit_factor | 0.7621 |
| gross_win_rate | 0.4395 |
| sharpe_ratio | -8.3343 |
| sortino_ratio | -3.8204 |
| max_drawdown | 0.9284 |
| cagr | -0.8443 |
| net_avg_win | 28.7873 |
| net_avg_loss | -46.3038 |
| avg_hold_time_bars | 7.0443 |
| exposure | 0.3418 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
