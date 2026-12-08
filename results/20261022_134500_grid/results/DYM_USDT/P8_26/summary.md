# EMA Hourly Continuation — DYM/USDT P8_26

**Symbol:** DYM/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 713 |
| net_profit_factor | 0.4674 |
| net_win_rate | 0.4642 |
| gross_profit_factor | 0.8386 |
| gross_win_rate | 0.4811 |
| sharpe_ratio | -7.5180 |
| sortino_ratio | -3.8238 |
| max_drawdown | 0.9249 |
| cagr | -0.8438 |
| net_avg_win | 24.4259 |
| net_avg_loss | -45.2842 |
| avg_hold_time_bars | 5.1599 |
| exposure | 0.3066 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
