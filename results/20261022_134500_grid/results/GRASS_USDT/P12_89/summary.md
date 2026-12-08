# EMA Hourly Continuation — GRASS/USDT P12_89

**Symbol:** GRASS/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.6365 |
| net_win_rate | 0.4692 |
| gross_profit_factor | 0.9344 |
| gross_win_rate | 0.4846 |
| sharpe_ratio | -3.5881 |
| sortino_ratio | -1.3490 |
| max_drawdown | 0.5959 |
| cagr | -0.4753 |
| net_avg_win | 56.1150 |
| net_avg_loss | -77.9460 |
| avg_hold_time_bars | 16.9128 |
| exposure | 0.5497 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
