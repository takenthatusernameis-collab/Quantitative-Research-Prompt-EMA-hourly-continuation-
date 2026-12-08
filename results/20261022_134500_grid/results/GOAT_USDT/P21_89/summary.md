# EMA Hourly Continuation — GOAT/USDT P21_89

**Symbol:** GOAT/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 394 |
| net_profit_factor | 0.4763 |
| net_win_rate | 0.4315 |
| gross_profit_factor | 0.7558 |
| gross_win_rate | 0.4492 |
| sharpe_ratio | -5.6325 |
| sortino_ratio | -2.1109 |
| max_drawdown | 0.7820 |
| cagr | -0.6399 |
| net_avg_win | 40.4456 |
| net_avg_loss | -64.4443 |
| avg_hold_time_bars | 12.6066 |
| exposure | 0.4105 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
