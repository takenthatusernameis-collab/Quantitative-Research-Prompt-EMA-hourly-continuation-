# EMA Hourly Continuation — DMTR/USDT P20_89

**Symbol:** DMTR/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 350 |
| net_profit_factor | 0.6262 |
| net_win_rate | 0.4743 |
| gross_profit_factor | 0.9541 |
| gross_win_rate | 0.4829 |
| sharpe_ratio | -3.8519 |
| sortino_ratio | -1.3759 |
| max_drawdown | 0.6159 |
| cagr | -0.4815 |
| net_avg_win | 59.8733 |
| net_avg_loss | -86.2589 |
| avg_hold_time_bars | 11.2371 |
| exposure | 0.3277 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
