# EMA Hourly Continuation — F/USDT P20_21

**Symbol:** F/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 686 |
| net_profit_factor | 0.1832 |
| net_win_rate | 0.3076 |
| gross_profit_factor | 0.6879 |
| gross_win_rate | 0.4111 |
| sharpe_ratio | -17.7414 |
| sortino_ratio | -9.5199 |
| max_drawdown | 0.9993 |
| cagr | -0.9951 |
| net_avg_win | 10.6259 |
| net_avg_loss | -25.7584 |
| avg_hold_time_bars | 2.3353 |
| exposure | 0.1335 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
