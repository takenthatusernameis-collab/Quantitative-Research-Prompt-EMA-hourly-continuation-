# EMA Hourly Continuation — ALEPH/USDT P20_21

**Symbol:** ALEPH/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 491 |
| net_profit_factor | 0.1247 |
| net_win_rate | 0.2831 |
| gross_profit_factor | 0.5235 |
| gross_win_rate | 0.3849 |
| sharpe_ratio | -15.4680 |
| sortino_ratio | -7.1171 |
| max_drawdown | 0.9960 |
| cagr | -0.9822 |
| net_avg_win | 10.2109 |
| net_avg_loss | -32.3274 |
| avg_hold_time_bars | 2.8452 |
| exposure | 0.1164 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
