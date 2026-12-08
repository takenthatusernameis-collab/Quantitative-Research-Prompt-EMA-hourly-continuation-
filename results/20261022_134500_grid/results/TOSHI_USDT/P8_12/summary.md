# EMA Hourly Continuation — TOSHI/USDT P8_12

**Symbol:** TOSHI/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1015 |
| net_profit_factor | 0.2589 |
| net_win_rate | 0.3635 |
| gross_profit_factor | 0.6191 |
| gross_win_rate | 0.4315 |
| sharpe_ratio | -17.1827 |
| sortino_ratio | -10.6475 |
| max_drawdown | 0.9995 |
| cagr | -0.9961 |
| net_avg_win | 9.4647 |
| net_avg_loss | -20.8790 |
| avg_hold_time_bars | 1.8877 |
| exposure | 0.1584 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
