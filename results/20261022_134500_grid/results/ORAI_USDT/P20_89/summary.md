# EMA Hourly Continuation — ORAI/USDT P20_89

**Symbol:** ORAI/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 463 |
| net_profit_factor | 0.6739 |
| net_win_rate | 0.4708 |
| gross_profit_factor | 0.9357 |
| gross_win_rate | 0.4730 |
| sharpe_ratio | -3.8347 |
| sortino_ratio | -1.5778 |
| max_drawdown | 0.6507 |
| cagr | -0.5242 |
| net_avg_win | 60.5114 |
| net_avg_loss | -79.9012 |
| avg_hold_time_bars | 9.1555 |
| exposure | 0.3533 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
