# EMA Hourly Continuation — PORTAL/USDT P26_55

**Symbol:** PORTAL/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 559 |
| net_profit_factor | 0.5141 |
| net_win_rate | 0.4812 |
| gross_profit_factor | 0.8963 |
| gross_win_rate | 0.4919 |
| sharpe_ratio | -5.9660 |
| sortino_ratio | -2.7165 |
| max_drawdown | 0.8342 |
| cagr | -0.7255 |
| net_avg_win | 32.6422 |
| net_avg_loss | -58.8926 |
| avg_hold_time_bars | 4.4848 |
| exposure | 0.2089 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
