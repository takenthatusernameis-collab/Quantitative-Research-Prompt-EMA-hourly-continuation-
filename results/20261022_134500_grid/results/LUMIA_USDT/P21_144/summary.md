# EMA Hourly Continuation — LUMIA/USDT P21_144

**Symbol:** LUMIA/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 230 |
| net_profit_factor | 0.6778 |
| net_win_rate | 0.4870 |
| gross_profit_factor | 0.9400 |
| gross_win_rate | 0.4913 |
| sharpe_ratio | -2.2255 |
| sortino_ratio | -0.6355 |
| max_drawdown | 0.3946 |
| cagr | -0.2651 |
| net_avg_win | 65.0734 |
| net_avg_loss | -91.1307 |
| avg_hold_time_bars | 32.4565 |
| exposure | 0.6170 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
