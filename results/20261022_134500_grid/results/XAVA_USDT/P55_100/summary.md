# EMA Hourly Continuation — XAVA/USDT P55_100

**Symbol:** XAVA/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 254 |
| net_profit_factor | 0.2077 |
| net_win_rate | 0.3504 |
| gross_profit_factor | 0.5540 |
| gross_win_rate | 0.3858 |
| sharpe_ratio | -8.6894 |
| sortino_ratio | -2.7107 |
| max_drawdown | 0.8704 |
| cagr | -0.7723 |
| net_avg_win | 25.5746 |
| net_avg_loss | -66.4168 |
| avg_hold_time_bars | 7.6614 |
| exposure | 0.1622 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
