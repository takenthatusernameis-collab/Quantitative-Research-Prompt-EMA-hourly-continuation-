# EMA Hourly Continuation — NPC/USDT P12_100

**Symbol:** NPC/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 388 |
| net_profit_factor | 0.6848 |
| net_win_rate | 0.4794 |
| gross_profit_factor | 0.9353 |
| gross_win_rate | 0.4845 |
| sharpe_ratio | -3.1627 |
| sortino_ratio | -1.1836 |
| max_drawdown | 0.5494 |
| cagr | -0.4354 |
| net_avg_win | 63.4150 |
| net_avg_loss | -85.2693 |
| avg_hold_time_bars | 15.3144 |
| exposure | 0.4952 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
