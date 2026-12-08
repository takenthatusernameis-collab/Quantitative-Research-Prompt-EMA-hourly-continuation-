# EMA Hourly Continuation — ORAI/USDT P8_21

**Symbol:** ORAI/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 873 |
| net_profit_factor | 0.4708 |
| net_win_rate | 0.4135 |
| gross_profit_factor | 0.8903 |
| gross_win_rate | 0.4273 |
| sharpe_ratio | -10.6270 |
| sortino_ratio | -5.9275 |
| max_drawdown | 0.9837 |
| cagr | -0.9505 |
| net_avg_win | 24.2454 |
| net_avg_loss | -36.3083 |
| avg_hold_time_bars | 3.2520 |
| exposure | 0.2366 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
