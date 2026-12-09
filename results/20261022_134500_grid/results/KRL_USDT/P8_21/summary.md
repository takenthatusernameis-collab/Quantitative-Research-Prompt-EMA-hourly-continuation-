# EMA Hourly Continuation — KRL/USDT P8_21

**Symbol:** KRL/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 428 |
| net_profit_factor | 0.1468 |
| net_win_rate | 0.2827 |
| gross_profit_factor | 0.7183 |
| gross_win_rate | 0.4486 |
| sharpe_ratio | -14.7107 |
| sortino_ratio | -6.4449 |
| max_drawdown | 0.9926 |
| cagr | -0.9723 |
| net_avg_win | 14.1195 |
| net_avg_loss | -37.8988 |
| avg_hold_time_bars | 10.6472 |
| exposure | 0.3797 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
