# EMA Hourly Continuation — NPC/USDT P20_144

**Symbol:** NPC/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 310 |
| net_profit_factor | 0.6501 |
| net_win_rate | 0.4645 |
| gross_profit_factor | 0.8538 |
| gross_win_rate | 0.4645 |
| sharpe_ratio | -3.1525 |
| sortino_ratio | -1.0536 |
| max_drawdown | 0.5331 |
| cagr | -0.3980 |
| net_avg_win | 64.6423 |
| net_avg_loss | -86.2551 |
| avg_hold_time_bars | 17.2065 |
| exposure | 0.4445 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
