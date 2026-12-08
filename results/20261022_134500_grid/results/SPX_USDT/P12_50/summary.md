# EMA Hourly Continuation — SPX/USDT P12_50

**Symbol:** SPX/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 625 |
| net_profit_factor | 0.6395 |
| net_win_rate | 0.4720 |
| gross_profit_factor | 0.9764 |
| gross_win_rate | 0.4848 |
| sharpe_ratio | -5.4043 |
| sortino_ratio | -2.5559 |
| max_drawdown | 0.8211 |
| cagr | -0.7071 |
| net_avg_win | 49.1057 |
| net_avg_loss | -68.6420 |
| avg_hold_time_bars | 6.5024 |
| exposure | 0.3359 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
