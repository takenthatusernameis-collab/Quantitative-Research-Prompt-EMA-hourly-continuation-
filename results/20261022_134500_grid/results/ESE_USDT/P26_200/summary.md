# EMA Hourly Continuation — ESE/USDT P26_200

**Symbol:** ESE/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 326 |
| net_profit_factor | 0.7158 |
| net_win_rate | 0.4816 |
| gross_profit_factor | 0.9032 |
| gross_win_rate | 0.4816 |
| sharpe_ratio | -1.7383 |
| sortino_ratio | -0.4449 |
| max_drawdown | 0.4747 |
| cagr | -0.1873 |
| net_avg_win | 65.1255 |
| net_avg_loss | -84.5184 |
| avg_hold_time_bars | 42.8006 |
| exposure | 0.6342 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
