# EMA Hourly Continuation — PONKE/USDT P34_100

**Symbol:** PONKE/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 465 |
| net_profit_factor | 0.5155 |
| net_win_rate | 0.4129 |
| gross_profit_factor | 0.7943 |
| gross_win_rate | 0.4151 |
| sharpe_ratio | -6.9548 |
| sortino_ratio | -2.8265 |
| max_drawdown | 0.8517 |
| cagr | -0.7489 |
| net_avg_win | 47.2009 |
| net_avg_loss | -64.3942 |
| avg_hold_time_bars | 6.1720 |
| exposure | 0.2372 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
