# EMA Hourly Continuation — F/USDT P12_26

**Symbol:** F/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 739 |
| net_profit_factor | 0.4091 |
| net_win_rate | 0.4371 |
| gross_profit_factor | 0.8629 |
| gross_win_rate | 0.4723 |
| sharpe_ratio | -10.6880 |
| sortino_ratio | -5.5307 |
| max_drawdown | 0.9810 |
| cagr | -0.9422 |
| net_avg_win | 21.0006 |
| net_avg_loss | -39.8596 |
| avg_hold_time_bars | 3.6022 |
| exposure | 0.2218 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
