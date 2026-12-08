# EMA Hourly Continuation — FORT/USDT P20_55

**Symbol:** FORT/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 481 |
| net_profit_factor | 0.4673 |
| net_win_rate | 0.4262 |
| gross_profit_factor | 0.8907 |
| gross_win_rate | 0.4553 |
| sharpe_ratio | -6.6670 |
| sortino_ratio | -2.7757 |
| max_drawdown | 0.8417 |
| cagr | -0.7353 |
| net_avg_win | 35.9655 |
| net_avg_loss | -57.1638 |
| avg_hold_time_bars | 6.5301 |
| exposure | 0.2597 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
