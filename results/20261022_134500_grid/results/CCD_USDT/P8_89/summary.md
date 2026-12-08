# EMA Hourly Continuation — CCD/USDT P8_89

**Symbol:** CCD/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 707 |
| net_profit_factor | 0.4984 |
| net_win_rate | 0.4540 |
| gross_profit_factor | 0.9613 |
| gross_win_rate | 0.4724 |
| sharpe_ratio | -5.1124 |
| sortino_ratio | -1.8738 |
| max_drawdown | 0.9089 |
| cagr | -0.6102 |
| net_avg_win | 28.0840 |
| net_avg_loss | -46.8559 |
| avg_hold_time_bars | 17.0467 |
| exposure | 0.5454 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
