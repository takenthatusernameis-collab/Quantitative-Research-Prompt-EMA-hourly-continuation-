# EMA Hourly Continuation — CHILLGUY/USDT P12_89

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 408 |
| net_profit_factor | 0.5582 |
| net_win_rate | 0.4436 |
| gross_profit_factor | 0.8155 |
| gross_win_rate | 0.4559 |
| sharpe_ratio | -4.6874 |
| sortino_ratio | -1.7916 |
| max_drawdown | 0.6953 |
| cagr | -0.5770 |
| net_avg_win | 48.3308 |
| net_avg_loss | -69.0349 |
| avg_hold_time_bars | 15.9632 |
| exposure | 0.5427 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
