# EMA Hourly Continuation — HFT/USDT P12_20

**Symbol:** HFT/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 685 |
| net_profit_factor | 0.2638 |
| net_win_rate | 0.3591 |
| gross_profit_factor | 0.5893 |
| gross_win_rate | 0.3839 |
| sharpe_ratio | -13.0295 |
| sortino_ratio | -6.5615 |
| max_drawdown | 0.9906 |
| cagr | -0.9657 |
| net_avg_win | 14.4301 |
| net_avg_loss | -30.6492 |
| avg_hold_time_bars | 5.1299 |
| exposure | 0.2904 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
