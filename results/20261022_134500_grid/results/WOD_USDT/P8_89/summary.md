# EMA Hourly Continuation — WOD/USDT P8_89

**Symbol:** WOD/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 394 |
| net_profit_factor | 0.4188 |
| net_win_rate | 0.4188 |
| gross_profit_factor | 0.7914 |
| gross_win_rate | 0.4416 |
| sharpe_ratio | -6.0659 |
| sortino_ratio | -2.2417 |
| max_drawdown | 0.7939 |
| cagr | -0.6821 |
| net_avg_win | 34.5818 |
| net_avg_loss | -59.4987 |
| avg_hold_time_bars | 19.1447 |
| exposure | 0.6286 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
