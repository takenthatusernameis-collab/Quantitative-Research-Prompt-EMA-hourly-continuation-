# EMA Hourly Continuation — MAV/USDT P12_26

**Symbol:** MAV/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 567 |
| net_profit_factor | 0.4653 |
| net_win_rate | 0.4162 |
| gross_profit_factor | 0.8467 |
| gross_win_rate | 0.4427 |
| sharpe_ratio | -8.3382 |
| sortino_ratio | -3.8033 |
| max_drawdown | 0.9216 |
| cagr | -0.8369 |
| net_avg_win | 33.8638 |
| net_avg_loss | -51.8861 |
| avg_hold_time_bars | 4.8889 |
| exposure | 0.2291 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
