# EMA Hourly Continuation — GAS/USDT P34_89

**Symbol:** GAS/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 372 |
| net_profit_factor | 0.4235 |
| net_win_rate | 0.4086 |
| gross_profit_factor | 0.8060 |
| gross_win_rate | 0.4220 |
| sharpe_ratio | -7.4788 |
| sortino_ratio | -2.7692 |
| max_drawdown | 0.8473 |
| cagr | -0.7386 |
| net_avg_win | 40.6390 |
| net_avg_loss | -66.2992 |
| avg_hold_time_bars | 9.9704 |
| exposure | 0.3091 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
