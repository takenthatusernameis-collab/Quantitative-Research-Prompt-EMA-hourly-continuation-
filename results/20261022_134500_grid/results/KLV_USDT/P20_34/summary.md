# EMA Hourly Continuation — KLV/USDT P20_34

**Symbol:** KLV/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 605 |
| net_profit_factor | 0.2621 |
| net_win_rate | 0.3521 |
| gross_profit_factor | 0.7214 |
| gross_win_rate | 0.3917 |
| sharpe_ratio | -14.0538 |
| sortino_ratio | -6.8079 |
| max_drawdown | 0.9935 |
| cagr | -0.9745 |
| net_avg_win | 16.5654 |
| net_avg_loss | -34.3438 |
| avg_hold_time_bars | 3.3570 |
| exposure | 0.1693 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
