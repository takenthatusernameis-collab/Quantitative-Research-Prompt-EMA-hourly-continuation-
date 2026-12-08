# EMA Hourly Continuation — AGI/USDT P12_89

**Symbol:** AGI/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.5670 |
| net_win_rate | 0.4403 |
| gross_profit_factor | 0.9047 |
| gross_win_rate | 0.4602 |
| sharpe_ratio | -4.6339 |
| sortino_ratio | -1.6580 |
| max_drawdown | 0.6667 |
| cagr | -0.5432 |
| net_avg_win | 55.5874 |
| net_avg_loss | -77.1427 |
| avg_hold_time_bars | 19.0540 |
| exposure | 0.5589 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
