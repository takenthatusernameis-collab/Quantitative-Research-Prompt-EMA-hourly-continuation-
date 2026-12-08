# EMA Hourly Continuation — GAS/USDT P21_89

**Symbol:** GAS/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 379 |
| net_profit_factor | 0.4564 |
| net_win_rate | 0.4327 |
| gross_profit_factor | 0.8255 |
| gross_win_rate | 0.4512 |
| sharpe_ratio | -6.5247 |
| sortino_ratio | -2.4096 |
| max_drawdown | 0.8163 |
| cagr | -0.6962 |
| net_avg_win | 41.1836 |
| net_avg_loss | -68.8301 |
| avg_hold_time_bars | 13.0053 |
| exposure | 0.4108 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
