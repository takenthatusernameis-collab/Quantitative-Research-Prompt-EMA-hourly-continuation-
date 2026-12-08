# EMA Hourly Continuation — ORAI/USDT P20_100

**Symbol:** ORAI/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 416 |
| net_profit_factor | 0.7191 |
| net_win_rate | 0.4856 |
| gross_profit_factor | 0.9914 |
| gross_win_rate | 0.4904 |
| sharpe_ratio | -2.9657 |
| sortino_ratio | -1.1571 |
| max_drawdown | 0.5444 |
| cagr | -0.4200 |
| net_avg_win | 66.6352 |
| net_avg_loss | -87.4696 |
| avg_hold_time_bars | 11.0841 |
| exposure | 0.3842 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
