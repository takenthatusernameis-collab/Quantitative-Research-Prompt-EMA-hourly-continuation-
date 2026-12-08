# EMA Hourly Continuation — GHX/USDT P20_34

**Symbol:** GHX/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 583 |
| net_profit_factor | 0.2055 |
| net_win_rate | 0.3208 |
| gross_profit_factor | 0.5410 |
| gross_win_rate | 0.3619 |
| sharpe_ratio | -14.1567 |
| sortino_ratio | -6.6676 |
| max_drawdown | 0.9929 |
| cagr | -0.9726 |
| net_avg_win | 13.7299 |
| net_avg_loss | -31.5533 |
| avg_hold_time_bars | 3.9005 |
| exposure | 0.1895 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
