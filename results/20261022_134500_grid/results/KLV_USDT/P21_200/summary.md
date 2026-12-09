# EMA Hourly Continuation — KLV/USDT P21_200

**Symbol:** KLV/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 143 |
| net_profit_factor | 0.5121 |
| net_win_rate | 0.4545 |
| gross_profit_factor | 0.8284 |
| gross_win_rate | 0.4615 |
| sharpe_ratio | -3.2153 |
| sortino_ratio | -0.7193 |
| max_drawdown | 0.4295 |
| cagr | -0.3077 |
| net_avg_win | 63.9012 |
| net_avg_loss | -103.9847 |
| avg_hold_time_bars | 58.8951 |
| exposure | 0.7018 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
