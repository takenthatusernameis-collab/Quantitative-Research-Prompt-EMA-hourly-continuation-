# EMA Hourly Continuation — WELL/USDT P8_21

**Symbol:** WELL/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 786 |
| net_profit_factor | 0.3709 |
| net_win_rate | 0.4020 |
| gross_profit_factor | 0.7747 |
| gross_win_rate | 0.4249 |
| sharpe_ratio | -11.7223 |
| sortino_ratio | -6.2539 |
| max_drawdown | 0.9872 |
| cagr | -0.9581 |
| net_avg_win | 18.4182 |
| net_avg_loss | -33.3841 |
| avg_hold_time_bars | 4.4453 |
| exposure | 0.2912 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
