# EMA Hourly Continuation — WILD/USDT P12_26

**Symbol:** WILD/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 730 |
| net_profit_factor | 0.4943 |
| net_win_rate | 0.4137 |
| gross_profit_factor | 0.9218 |
| gross_win_rate | 0.4260 |
| sharpe_ratio | -9.7264 |
| sortino_ratio | -5.0029 |
| max_drawdown | 0.9693 |
| cagr | -0.9146 |
| net_avg_win | 31.2480 |
| net_avg_loss | -44.6093 |
| avg_hold_time_bars | 3.3822 |
| exposure | 0.2057 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
