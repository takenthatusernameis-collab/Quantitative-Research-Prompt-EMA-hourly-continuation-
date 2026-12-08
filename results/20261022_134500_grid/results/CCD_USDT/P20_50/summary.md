# EMA Hourly Continuation — CCD/USDT P20_50

**Symbol:** CCD/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 771 |
| net_profit_factor | 0.2340 |
| net_win_rate | 0.4008 |
| gross_profit_factor | 0.8134 |
| gross_win_rate | 0.4397 |
| sharpe_ratio | -8.6123 |
| sortino_ratio | -3.3274 |
| max_drawdown | 0.9891 |
| cagr | -0.8327 |
| net_avg_win | 9.7772 |
| net_avg_loss | -27.9464 |
| avg_hold_time_bars | 6.5045 |
| exposure | 0.2269 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
