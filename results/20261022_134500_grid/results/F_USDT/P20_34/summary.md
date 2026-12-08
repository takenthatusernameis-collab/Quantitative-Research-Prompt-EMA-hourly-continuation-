# EMA Hourly Continuation — F/USDT P20_34

**Symbol:** F/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 652 |
| net_profit_factor | 0.4290 |
| net_win_rate | 0.4371 |
| gross_profit_factor | 0.9366 |
| gross_win_rate | 0.4647 |
| sharpe_ratio | -10.3669 |
| sortino_ratio | -5.0778 |
| max_drawdown | 0.9722 |
| cagr | -0.9232 |
| net_avg_win | 25.5746 |
| net_avg_loss | -46.2986 |
| avg_hold_time_bars | 3.3236 |
| exposure | 0.1806 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
