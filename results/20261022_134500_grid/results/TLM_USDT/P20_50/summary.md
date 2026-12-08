# EMA Hourly Continuation — TLM/USDT P20_50

**Symbol:** TLM/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 549 |
| net_profit_factor | 0.3861 |
| net_win_rate | 0.4189 |
| gross_profit_factor | 0.7205 |
| gross_win_rate | 0.4444 |
| sharpe_ratio | -8.2854 |
| sortino_ratio | -3.6758 |
| max_drawdown | 0.9227 |
| cagr | -0.8370 |
| net_avg_win | 25.1149 |
| net_avg_loss | -46.8971 |
| avg_hold_time_bars | 4.8306 |
| exposure | 0.2192 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
