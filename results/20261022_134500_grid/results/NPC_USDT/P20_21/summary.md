# EMA Hourly Continuation — NPC/USDT P20_21

**Symbol:** NPC/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 612 |
| net_profit_factor | 0.2528 |
| net_win_rate | 0.3268 |
| gross_profit_factor | 0.7135 |
| gross_win_rate | 0.3725 |
| sharpe_ratio | -15.0130 |
| sortino_ratio | -7.3515 |
| max_drawdown | 0.9961 |
| cagr | -0.9821 |
| net_avg_win | 16.8515 |
| net_avg_loss | -32.3540 |
| avg_hold_time_bars | 1.8235 |
| exposure | 0.0930 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
