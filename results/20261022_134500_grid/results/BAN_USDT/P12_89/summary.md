# EMA Hourly Continuation — BAN/USDT P12_89

**Symbol:** BAN/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 421 |
| net_profit_factor | 0.4462 |
| net_win_rate | 0.3943 |
| gross_profit_factor | 0.7205 |
| gross_win_rate | 0.4181 |
| sharpe_ratio | -7.3847 |
| sortino_ratio | -2.8644 |
| max_drawdown | 0.8593 |
| cagr | -0.7549 |
| net_avg_win | 41.4625 |
| net_avg_loss | -60.4927 |
| avg_hold_time_bars | 14.5012 |
| exposure | 0.5088 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
