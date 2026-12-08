# EMA Hourly Continuation — ACS/USDT P20_144

**Symbol:** ACS/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 415 |
| net_profit_factor | 0.3841 |
| net_win_rate | 0.3518 |
| gross_profit_factor | 0.5537 |
| gross_win_rate | 0.3614 |
| sharpe_ratio | -8.3014 |
| sortino_ratio | -3.1963 |
| max_drawdown | 0.8824 |
| cagr | -0.7877 |
| net_avg_win | 37.6845 |
| net_avg_loss | -53.2550 |
| avg_hold_time_bars | 15.6410 |
| exposure | 0.5365 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
