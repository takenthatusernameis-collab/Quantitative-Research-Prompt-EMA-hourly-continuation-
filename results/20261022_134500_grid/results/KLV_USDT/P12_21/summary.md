# EMA Hourly Continuation — KLV/USDT P12_21

**Symbol:** KLV/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 774 |
| net_profit_factor | 0.2089 |
| net_win_rate | 0.3023 |
| gross_profit_factor | 0.5803 |
| gross_win_rate | 0.3501 |
| sharpe_ratio | -18.1462 |
| sortino_ratio | -10.1405 |
| max_drawdown | 0.9995 |
| cagr | -0.9958 |
| net_avg_win | 11.2758 |
| net_avg_loss | -23.3945 |
| avg_hold_time_bars | 2.7972 |
| exposure | 0.1804 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
