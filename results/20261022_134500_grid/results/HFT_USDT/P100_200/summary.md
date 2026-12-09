# EMA Hourly Continuation — HFT/USDT P100_200

**Symbol:** HFT/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 245 |
| net_profit_factor | 0.6993 |
| net_win_rate | 0.5061 |
| gross_profit_factor | 1.0703 |
| gross_win_rate | 0.5184 |
| sharpe_ratio | -2.3085 |
| sortino_ratio | -0.6907 |
| max_drawdown | 0.4336 |
| cagr | -0.2789 |
| net_avg_win | 68.1405 |
| net_avg_loss | -99.8627 |
| avg_hold_time_bars | 9.5102 |
| exposure | 0.1926 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
