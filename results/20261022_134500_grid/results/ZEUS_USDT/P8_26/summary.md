# EMA Hourly Continuation — ZEUS/USDT P8_26

**Symbol:** ZEUS/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1089 |
| net_profit_factor | 0.4837 |
| net_win_rate | 0.3636 |
| gross_profit_factor | 0.7725 |
| gross_win_rate | 0.3701 |
| sharpe_ratio | -13.9669 |
| sortino_ratio | -8.7545 |
| max_drawdown | 0.9972 |
| cagr | -0.9864 |
| net_avg_win | 23.5881 |
| net_avg_loss | -27.8687 |
| avg_hold_time_bars | 3.4040 |
| exposure | 0.3089 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
