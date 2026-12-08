# EMA Hourly Continuation — ADX/USDT P8_89

**Symbol:** ADX/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 387 |
| net_profit_factor | 0.5611 |
| net_win_rate | 0.4755 |
| gross_profit_factor | 0.9778 |
| gross_win_rate | 0.4910 |
| sharpe_ratio | -4.8352 |
| sortino_ratio | -1.8172 |
| max_drawdown | 0.7063 |
| cagr | -0.5822 |
| net_avg_win | 48.4641 |
| net_avg_loss | -78.2856 |
| avg_hold_time_bars | 17.6977 |
| exposure | 0.5707 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
