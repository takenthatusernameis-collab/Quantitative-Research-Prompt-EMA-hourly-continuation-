# EMA Hourly Continuation — C98/USDT P20_34

**Symbol:** C98/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 616 |
| net_profit_factor | 0.3589 |
| net_win_rate | 0.4058 |
| gross_profit_factor | 0.7942 |
| gross_win_rate | 0.4432 |
| sharpe_ratio | -10.7095 |
| sortino_ratio | -5.0897 |
| max_drawdown | 0.9730 |
| cagr | -0.9256 |
| net_avg_win | 21.7517 |
| net_avg_loss | -41.4020 |
| avg_hold_time_bars | 3.5503 |
| exposure | 0.1822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
