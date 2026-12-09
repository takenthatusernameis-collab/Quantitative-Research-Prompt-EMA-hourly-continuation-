# EMA Hourly Continuation — DENT/USDT P20_34

**Symbol:** DENT/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 787 |
| net_profit_factor | 0.3110 |
| net_win_rate | 0.3024 |
| gross_profit_factor | 0.6072 |
| gross_win_rate | 0.3139 |
| sharpe_ratio | -15.2439 |
| sortino_ratio | -8.2183 |
| max_drawdown | 0.9965 |
| cagr | -0.9837 |
| net_avg_win | 18.9003 |
| net_avg_loss | -26.3439 |
| avg_hold_time_bars | 3.0546 |
| exposure | 0.2003 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
