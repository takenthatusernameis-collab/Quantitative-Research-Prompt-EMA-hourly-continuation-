# EMA Hourly Continuation — WOD/USDT P55_100

**Symbol:** WOD/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 324 |
| net_profit_factor | 0.3274 |
| net_win_rate | 0.4012 |
| gross_profit_factor | 0.7725 |
| gross_win_rate | 0.4321 |
| sharpe_ratio | -6.8255 |
| sortino_ratio | -2.3034 |
| max_drawdown | 0.8072 |
| cagr | -0.6953 |
| net_avg_win | 30.0928 |
| net_avg_loss | -61.5925 |
| avg_hold_time_bars | 6.1975 |
| exposure | 0.1673 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
