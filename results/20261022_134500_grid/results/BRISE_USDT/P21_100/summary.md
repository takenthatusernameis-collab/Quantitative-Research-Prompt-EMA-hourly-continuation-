# EMA Hourly Continuation — BRISE/USDT P21_100

**Symbol:** BRISE/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 523 |
| net_profit_factor | 0.4090 |
| net_win_rate | 0.3480 |
| gross_profit_factor | 0.6126 |
| gross_win_rate | 0.3480 |
| sharpe_ratio | -9.4325 |
| sortino_ratio | -4.1509 |
| max_drawdown | 0.9353 |
| cagr | -0.8586 |
| net_avg_win | 35.4227 |
| net_avg_loss | -46.2199 |
| avg_hold_time_bars | 8.9579 |
| exposure | 0.3904 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
