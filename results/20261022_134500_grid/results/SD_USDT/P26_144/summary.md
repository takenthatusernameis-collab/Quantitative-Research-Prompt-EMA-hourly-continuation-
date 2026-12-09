# EMA Hourly Continuation — SD/USDT P26_144

**Symbol:** SD/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.5600 |
| net_win_rate | 0.4381 |
| gross_profit_factor | 0.8005 |
| gross_win_rate | 0.4444 |
| sharpe_ratio | -4.1670 |
| sortino_ratio | -1.4067 |
| max_drawdown | 0.6328 |
| cagr | -0.4822 |
| net_avg_win | 55.0521 |
| net_avg_loss | -76.6506 |
| avg_hold_time_bars | 16.3270 |
| exposure | 0.4251 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
