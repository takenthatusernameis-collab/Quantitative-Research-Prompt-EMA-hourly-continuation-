# EMA Hourly Continuation — TOSHI/USDT P12_89

**Symbol:** TOSHI/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 418 |
| net_profit_factor | 0.6484 |
| net_win_rate | 0.4785 |
| gross_profit_factor | 1.0142 |
| gross_win_rate | 0.4952 |
| sharpe_ratio | -4.1202 |
| sortino_ratio | -1.5946 |
| max_drawdown | 0.6849 |
| cagr | -0.5352 |
| net_avg_win | 60.1897 |
| net_avg_loss | -85.1664 |
| avg_hold_time_bars | 15.2273 |
| exposure | 0.5261 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
