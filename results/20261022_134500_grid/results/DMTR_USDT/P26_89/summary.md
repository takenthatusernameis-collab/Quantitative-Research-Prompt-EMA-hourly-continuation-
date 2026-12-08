# EMA Hourly Continuation — DMTR/USDT P26_89

**Symbol:** DMTR/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 322 |
| net_profit_factor | 0.5590 |
| net_win_rate | 0.4565 |
| gross_profit_factor | 0.8893 |
| gross_win_rate | 0.4689 |
| sharpe_ratio | -4.4482 |
| sortino_ratio | -1.5209 |
| max_drawdown | 0.6498 |
| cagr | -0.5203 |
| net_avg_win | 54.7122 |
| net_avg_loss | -82.2107 |
| avg_hold_time_bars | 9.5280 |
| exposure | 0.2557 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
