# EMA Hourly Continuation — WILD/USDT P12_34

**Symbol:** WILD/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 603 |
| net_profit_factor | 0.5490 |
| net_win_rate | 0.4345 |
| gross_profit_factor | 0.9304 |
| gross_win_rate | 0.4494 |
| sharpe_ratio | -7.3134 |
| sortino_ratio | -3.4221 |
| max_drawdown | 0.9048 |
| cagr | -0.8092 |
| net_avg_win | 41.6492 |
| net_avg_loss | -58.2935 |
| avg_hold_time_bars | 5.9685 |
| exposure | 0.2999 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
