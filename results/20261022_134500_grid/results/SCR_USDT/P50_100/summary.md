# EMA Hourly Continuation — SCR/USDT P50_100

**Symbol:** SCR/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 353 |
| net_profit_factor | 0.5355 |
| net_win_rate | 0.4618 |
| gross_profit_factor | 0.9186 |
| gross_win_rate | 0.4759 |
| sharpe_ratio | -4.9328 |
| sortino_ratio | -1.7667 |
| max_drawdown | 0.7045 |
| cagr | -0.5742 |
| net_avg_win | 48.7706 |
| net_avg_loss | -78.1267 |
| avg_hold_time_bars | 6.2153 |
| exposure | 0.1828 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
