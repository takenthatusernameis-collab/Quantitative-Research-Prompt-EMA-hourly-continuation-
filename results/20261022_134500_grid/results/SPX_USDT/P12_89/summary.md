# EMA Hourly Continuation — SPX/USDT P12_89

**Symbol:** SPX/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 436 |
| net_profit_factor | 0.6627 |
| net_win_rate | 0.4656 |
| gross_profit_factor | 0.9088 |
| gross_win_rate | 0.4679 |
| sharpe_ratio | -4.0266 |
| sortino_ratio | -1.5925 |
| max_drawdown | 0.6598 |
| cagr | -0.5329 |
| net_avg_win | 62.9666 |
| net_avg_loss | -82.7795 |
| avg_hold_time_bars | 13.9931 |
| exposure | 0.5043 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
