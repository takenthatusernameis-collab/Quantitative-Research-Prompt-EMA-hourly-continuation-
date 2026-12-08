# EMA Hourly Continuation — PONKE/USDT P20_55

**Symbol:** PONKE/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 645 |
| net_profit_factor | 0.4771 |
| net_win_rate | 0.3783 |
| gross_profit_factor | 0.8184 |
| gross_win_rate | 0.3876 |
| sharpe_ratio | -10.2278 |
| sortino_ratio | -4.9278 |
| max_drawdown | 0.9651 |
| cagr | -0.9107 |
| net_avg_win | 36.0708 |
| net_avg_loss | -45.9993 |
| avg_hold_time_bars | 4.7922 |
| exposure | 0.2555 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
