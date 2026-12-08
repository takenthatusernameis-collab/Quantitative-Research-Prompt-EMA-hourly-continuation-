# EMA Hourly Continuation — PONKE/USDT P8_20

**Symbol:** PONKE/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1011 |
| net_profit_factor | 0.3866 |
| net_win_rate | 0.3591 |
| gross_profit_factor | 0.7592 |
| gross_win_rate | 0.3808 |
| sharpe_ratio | -14.9757 |
| sortino_ratio | -9.0806 |
| max_drawdown | 0.9981 |
| cagr | -0.9893 |
| net_avg_win | 17.3316 |
| net_avg_loss | -25.1116 |
| avg_hold_time_bars | 3.0435 |
| exposure | 0.2543 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
