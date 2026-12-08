# EMA Hourly Continuation — CCD/USDT P12_50

**Symbol:** CCD/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 855 |
| net_profit_factor | 0.2855 |
| net_win_rate | 0.4023 |
| gross_profit_factor | 0.8404 |
| gross_win_rate | 0.4304 |
| sharpe_ratio | -8.7966 |
| sortino_ratio | -3.5543 |
| max_drawdown | 0.9918 |
| cagr | -0.8513 |
| net_avg_win | 11.5213 |
| net_avg_loss | -27.1656 |
| avg_hold_time_bars | 8.2643 |
| exposure | 0.3197 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
