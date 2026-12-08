# EMA Hourly Continuation — DMTR/USDT P8_89

**Symbol:** DMTR/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 426 |
| net_profit_factor | 0.5553 |
| net_win_rate | 0.4249 |
| gross_profit_factor | 0.8153 |
| gross_win_rate | 0.4366 |
| sharpe_ratio | -5.6829 |
| sortino_ratio | -2.2077 |
| max_drawdown | 0.7834 |
| cagr | -0.6640 |
| net_avg_win | 53.5038 |
| net_avg_loss | -71.1823 |
| avg_hold_time_bars | 15.4601 |
| exposure | 0.5488 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
