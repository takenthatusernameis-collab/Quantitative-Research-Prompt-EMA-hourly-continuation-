# EMA Hourly Continuation — ACS/USDT P21_50

**Symbol:** ACS/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 646 |
| net_profit_factor | 0.2453 |
| net_win_rate | 0.3204 |
| gross_profit_factor | 0.5250 |
| gross_win_rate | 0.3437 |
| sharpe_ratio | -13.6457 |
| sortino_ratio | -6.6417 |
| max_drawdown | 0.9910 |
| cagr | -0.9661 |
| net_avg_win | 15.5538 |
| net_avg_loss | -29.9007 |
| avg_hold_time_bars | 5.6625 |
| exposure | 0.3023 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
