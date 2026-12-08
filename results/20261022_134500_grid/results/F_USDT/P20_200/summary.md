# EMA Hourly Continuation — F/USDT P20_200

**Symbol:** F/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 252 |
| net_profit_factor | 0.5653 |
| net_win_rate | 0.4365 |
| gross_profit_factor | 0.8375 |
| gross_win_rate | 0.4484 |
| sharpe_ratio | -3.9583 |
| sortino_ratio | -1.2000 |
| max_drawdown | 0.5438 |
| cagr | -0.4309 |
| net_avg_win | 63.6031 |
| net_avg_loss | -87.1539 |
| avg_hold_time_bars | 29.6468 |
| exposure | 0.6226 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
