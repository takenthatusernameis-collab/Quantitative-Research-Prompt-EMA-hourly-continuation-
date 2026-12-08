# EMA Hourly Continuation — XAVA/USDT P8_50

**Symbol:** XAVA/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 499 |
| net_profit_factor | 0.3163 |
| net_win_rate | 0.4008 |
| gross_profit_factor | 0.7975 |
| gross_win_rate | 0.4329 |
| sharpe_ratio | -10.0378 |
| sortino_ratio | -4.2733 |
| max_drawdown | 0.9556 |
| cagr | -0.8955 |
| net_avg_win | 22.0805 |
| net_avg_loss | -46.6976 |
| avg_hold_time_bars | 11.7315 |
| exposure | 0.4878 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
