# EMA Hourly Continuation — DAO/USDT P20_100

**Symbol:** DAO/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 556 |
| net_profit_factor | 0.2284 |
| net_win_rate | 0.3058 |
| gross_profit_factor | 0.4222 |
| gross_win_rate | 0.3201 |
| sharpe_ratio | -12.1051 |
| sortino_ratio | -5.4966 |
| max_drawdown | 0.9762 |
| cagr | -0.9328 |
| net_avg_win | 16.9852 |
| net_avg_loss | -32.7456 |
| avg_hold_time_bars | 9.5755 |
| exposure | 0.4437 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
