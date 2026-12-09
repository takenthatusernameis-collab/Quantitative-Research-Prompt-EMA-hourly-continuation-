# EMA Hourly Continuation — COQ/USDT P26_55

**Symbol:** COQ/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 602 |
| net_profit_factor | 0.4512 |
| net_win_rate | 0.3522 |
| gross_profit_factor | 0.7289 |
| gross_win_rate | 0.3588 |
| sharpe_ratio | -10.5679 |
| sortino_ratio | -4.9745 |
| max_drawdown | 0.9645 |
| cagr | -0.9109 |
| net_avg_win | 37.3613 |
| net_avg_loss | -45.0163 |
| avg_hold_time_bars | 3.7076 |
| exposure | 0.1860 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
