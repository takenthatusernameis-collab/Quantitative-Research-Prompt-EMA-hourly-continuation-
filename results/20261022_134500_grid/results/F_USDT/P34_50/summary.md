# EMA Hourly Continuation — F/USDT P34_50

**Symbol:** F/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 484 |
| net_profit_factor | 0.3394 |
| net_win_rate | 0.3843 |
| gross_profit_factor | 0.7526 |
| gross_win_rate | 0.4421 |
| sharpe_ratio | -10.0236 |
| sortino_ratio | -4.2579 |
| max_drawdown | 0.9487 |
| cagr | -0.8849 |
| net_avg_win | 26.1889 |
| net_avg_loss | -48.1668 |
| avg_hold_time_bars | 5.1674 |
| exposure | 0.2084 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
