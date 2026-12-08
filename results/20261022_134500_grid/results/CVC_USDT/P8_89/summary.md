# EMA Hourly Continuation — CVC/USDT P8_89

**Symbol:** CVC/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.7021 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 0.9907 |
| gross_win_rate | 0.5038 |
| sharpe_ratio | -2.2042 |
| sortino_ratio | -0.6887 |
| max_drawdown | 0.4205 |
| cagr | -0.2736 |
| net_avg_win | 63.8022 |
| net_avg_loss | -90.8688 |
| avg_hold_time_bars | 29.5611 |
| exposure | 0.6454 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
