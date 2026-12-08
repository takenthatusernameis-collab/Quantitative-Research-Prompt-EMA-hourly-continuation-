# EMA Hourly Continuation — NPC/USDT P8_21

**Symbol:** NPC/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 823 |
| net_profit_factor | 0.5188 |
| net_win_rate | 0.4338 |
| gross_profit_factor | 0.8710 |
| gross_win_rate | 0.4423 |
| sharpe_ratio | -9.4450 |
| sortino_ratio | -5.1844 |
| max_drawdown | 0.9696 |
| cagr | -0.9203 |
| net_avg_win | 29.2546 |
| net_avg_loss | -43.1992 |
| avg_hold_time_bars | 3.3657 |
| exposure | 0.2308 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
