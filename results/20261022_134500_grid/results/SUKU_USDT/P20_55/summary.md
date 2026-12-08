# EMA Hourly Continuation — SUKU/USDT P20_55

**Symbol:** SUKU/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 835 |
| net_profit_factor | 0.4795 |
| net_win_rate | 0.4072 |
| gross_profit_factor | 0.8910 |
| gross_win_rate | 0.4287 |
| sharpe_ratio | -7.6260 |
| sortino_ratio | -3.1000 |
| max_drawdown | 0.9783 |
| cagr | -0.7802 |
| net_avg_win | 26.4962 |
| net_avg_loss | -37.9513 |
| avg_hold_time_bars | 6.9425 |
| exposure | 0.2635 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
