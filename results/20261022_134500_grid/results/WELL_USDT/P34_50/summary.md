# EMA Hourly Continuation — WELL/USDT P34_50

**Symbol:** WELL/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 423 |
| net_profit_factor | 0.3711 |
| net_win_rate | 0.4184 |
| gross_profit_factor | 0.8340 |
| gross_win_rate | 0.4563 |
| sharpe_ratio | -8.3998 |
| sortino_ratio | -3.3205 |
| max_drawdown | 0.9042 |
| cagr | -0.8162 |
| net_avg_win | 30.0618 |
| net_avg_loss | -58.2851 |
| avg_hold_time_bars | 4.1773 |
| exposure | 0.1472 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
