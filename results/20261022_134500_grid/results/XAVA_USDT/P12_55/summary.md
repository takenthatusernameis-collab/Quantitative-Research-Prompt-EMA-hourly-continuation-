# EMA Hourly Continuation — XAVA/USDT P12_55

**Symbol:** XAVA/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 444 |
| net_profit_factor | 0.2621 |
| net_win_rate | 0.3919 |
| gross_profit_factor | 0.6848 |
| gross_win_rate | 0.4234 |
| sharpe_ratio | -9.8423 |
| sortino_ratio | -3.9828 |
| max_drawdown | 0.9439 |
| cagr | -0.8773 |
| net_avg_win | 19.2645 |
| net_avg_loss | -47.3601 |
| avg_hold_time_bars | 11.1486 |
| exposure | 0.4125 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
