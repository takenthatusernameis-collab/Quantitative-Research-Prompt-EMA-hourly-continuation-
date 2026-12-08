# EMA Hourly Continuation — TLOS/USDT P12_55

**Symbol:** TLOS/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 399 |
| net_profit_factor | 0.4877 |
| net_win_rate | 0.4536 |
| gross_profit_factor | 1.0216 |
| gross_win_rate | 0.4812 |
| sharpe_ratio | -6.6826 |
| sortino_ratio | -2.5337 |
| max_drawdown | 0.8352 |
| cagr | -0.7254 |
| net_avg_win | 43.6439 |
| net_avg_loss | -74.2988 |
| avg_hold_time_bars | 11.8822 |
| exposure | 0.3951 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
