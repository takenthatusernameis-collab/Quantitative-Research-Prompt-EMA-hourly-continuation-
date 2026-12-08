# EMA Hourly Continuation — CHILLGUY/USDT P20_100

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 361 |
| net_profit_factor | 0.6835 |
| net_win_rate | 0.4820 |
| gross_profit_factor | 0.9394 |
| gross_win_rate | 0.4875 |
| sharpe_ratio | -2.9807 |
| sortino_ratio | -1.0826 |
| max_drawdown | 0.5227 |
| cagr | -0.3994 |
| net_avg_win | 62.3825 |
| net_avg_loss | -84.9238 |
| avg_hold_time_bars | 13.6427 |
| exposure | 0.4104 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
