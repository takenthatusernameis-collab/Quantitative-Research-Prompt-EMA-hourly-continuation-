# EMA Hourly Continuation — SUKU/USDT P8_12

**Symbol:** SUKU/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1280 |
| net_profit_factor | 0.1855 |
| net_win_rate | 0.3227 |
| gross_profit_factor | 0.5677 |
| gross_win_rate | 0.3781 |
| sharpe_ratio | -15.8160 |
| sortino_ratio | -8.2180 |
| max_drawdown | 1.0000 |
| cagr | -0.9879 |
| net_avg_win | 5.5130 |
| net_avg_loss | -14.1600 |
| avg_hold_time_bars | 3.4492 |
| exposure | 0.2007 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
