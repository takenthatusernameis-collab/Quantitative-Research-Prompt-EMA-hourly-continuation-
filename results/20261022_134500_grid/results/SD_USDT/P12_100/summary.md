# EMA Hourly Continuation — SD/USDT P12_100

**Symbol:** SD/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 421 |
| net_profit_factor | 0.4678 |
| net_win_rate | 0.4086 |
| gross_profit_factor | 0.6859 |
| gross_win_rate | 0.4181 |
| sharpe_ratio | -6.1710 |
| sortino_ratio | -2.3976 |
| max_drawdown | 0.7995 |
| cagr | -0.6808 |
| net_avg_win | 40.5435 |
| net_avg_loss | -59.8668 |
| avg_hold_time_bars | 14.1021 |
| exposure | 0.4908 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
