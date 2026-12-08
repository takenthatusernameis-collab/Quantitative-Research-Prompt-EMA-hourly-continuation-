# EMA Hourly Continuation — DMTR/USDT P20_144

**Symbol:** DMTR/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 288 |
| net_profit_factor | 0.6422 |
| net_win_rate | 0.4688 |
| gross_profit_factor | 0.9276 |
| gross_win_rate | 0.4757 |
| sharpe_ratio | -3.3454 |
| sortino_ratio | -1.0780 |
| max_drawdown | 0.5466 |
| cagr | -0.4020 |
| net_avg_win | 67.1970 |
| net_avg_loss | -92.3294 |
| avg_hold_time_bars | 18.2708 |
| exposure | 0.4385 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
