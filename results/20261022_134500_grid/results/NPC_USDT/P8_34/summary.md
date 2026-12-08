# EMA Hourly Continuation — NPC/USDT P8_34

**Symbol:** NPC/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 703 |
| net_profit_factor | 0.6507 |
| net_win_rate | 0.4836 |
| gross_profit_factor | 0.9930 |
| gross_win_rate | 0.4865 |
| sharpe_ratio | -5.4836 |
| sortino_ratio | -2.7672 |
| max_drawdown | 0.8425 |
| cagr | -0.7377 |
| net_avg_win | 46.0248 |
| net_avg_loss | -66.2512 |
| avg_hold_time_bars | 5.4154 |
| exposure | 0.3172 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
