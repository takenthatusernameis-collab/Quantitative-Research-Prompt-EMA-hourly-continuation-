# EMA Hourly Continuation — GAS/USDT P100_144

**Symbol:** GAS/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 294 |
| net_profit_factor | 0.3115 |
| net_win_rate | 0.3980 |
| gross_profit_factor | 0.7241 |
| gross_win_rate | 0.4252 |
| sharpe_ratio | -8.1378 |
| sortino_ratio | -2.7199 |
| max_drawdown | 0.8498 |
| cagr | -0.7480 |
| net_avg_win | 32.8207 |
| net_avg_loss | -69.6403 |
| avg_hold_time_bars | 5.8673 |
| exposure | 0.1437 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
