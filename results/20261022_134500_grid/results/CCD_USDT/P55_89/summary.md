# EMA Hourly Continuation — CCD/USDT P55_89

**Symbol:** CCD/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 509 |
| net_profit_factor | 0.2775 |
| net_win_rate | 0.4067 |
| gross_profit_factor | 0.6782 |
| gross_win_rate | 0.4204 |
| sharpe_ratio | -6.8647 |
| sortino_ratio | -2.1702 |
| max_drawdown | 0.9427 |
| cagr | -0.6763 |
| net_avg_win | 17.4758 |
| net_avg_loss | -43.1664 |
| avg_hold_time_bars | 5.6601 |
| exposure | 0.1304 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
