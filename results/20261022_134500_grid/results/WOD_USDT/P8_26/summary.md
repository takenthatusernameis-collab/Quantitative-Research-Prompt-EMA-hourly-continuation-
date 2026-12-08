# EMA Hourly Continuation — WOD/USDT P8_26

**Symbol:** WOD/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 732 |
| net_profit_factor | 0.2363 |
| net_win_rate | 0.3962 |
| gross_profit_factor | 0.7692 |
| gross_win_rate | 0.4221 |
| sharpe_ratio | -11.9187 |
| sortino_ratio | -6.0202 |
| max_drawdown | 0.9898 |
| cagr | -0.9640 |
| net_avg_win | 10.5592 |
| net_avg_loss | -29.3141 |
| avg_hold_time_bars | 4.6776 |
| exposure | 0.2853 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
