# EMA Hourly Continuation — ACS/USDT P20_100

**Symbol:** ACS/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 516 |
| net_profit_factor | 0.3229 |
| net_win_rate | 0.3450 |
| gross_profit_factor | 0.5086 |
| gross_win_rate | 0.3547 |
| sharpe_ratio | -10.0529 |
| sortino_ratio | -4.3196 |
| max_drawdown | 0.9472 |
| cagr | -0.8811 |
| net_avg_win | 25.3764 |
| net_avg_loss | -41.3874 |
| avg_hold_time_bars | 10.4031 |
| exposure | 0.4437 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
