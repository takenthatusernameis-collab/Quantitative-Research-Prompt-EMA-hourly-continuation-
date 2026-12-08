# EMA Hourly Continuation — SUPRA/USDT P21_26

**Symbol:** SUPRA/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 738 |
| net_profit_factor | 0.3127 |
| net_win_rate | 0.3008 |
| gross_profit_factor | 0.6880 |
| gross_win_rate | 0.3238 |
| sharpe_ratio | -16.4459 |
| sortino_ratio | -8.7402 |
| max_drawdown | 0.9984 |
| cagr | -0.9904 |
| net_avg_win | 20.4566 |
| net_avg_loss | -28.1474 |
| avg_hold_time_bars | 1.7886 |
| exposure | 0.1100 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
