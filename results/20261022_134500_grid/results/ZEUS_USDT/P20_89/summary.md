# EMA Hourly Continuation — ZEUS/USDT P20_89

**Symbol:** ZEUS/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 622 |
| net_profit_factor | 0.5534 |
| net_win_rate | 0.3875 |
| gross_profit_factor | 0.7792 |
| gross_win_rate | 0.3891 |
| sharpe_ratio | -8.3905 |
| sortino_ratio | -3.9729 |
| max_drawdown | 0.9301 |
| cagr | -0.8503 |
| net_avg_win | 47.6099 |
| net_avg_loss | -54.4146 |
| avg_hold_time_bars | 7.1592 |
| exposure | 0.3711 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
