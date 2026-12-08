# EMA Hourly Continuation — GAS/USDT P20_200

**Symbol:** GAS/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 212 |
| net_profit_factor | 0.6600 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0468 |
| gross_win_rate | 0.5094 |
| sharpe_ratio | -2.5673 |
| sortino_ratio | -0.7132 |
| max_drawdown | 0.3880 |
| cagr | -0.2870 |
| net_avg_win | 67.9210 |
| net_avg_loss | -102.9077 |
| avg_hold_time_bars | 36.3160 |
| exposure | 0.6416 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
