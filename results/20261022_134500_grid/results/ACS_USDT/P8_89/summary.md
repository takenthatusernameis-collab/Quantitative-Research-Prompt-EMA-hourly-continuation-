# EMA Hourly Continuation — ACS/USDT P8_89

**Symbol:** ACS/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 536 |
| net_profit_factor | 0.3352 |
| net_win_rate | 0.3489 |
| gross_profit_factor | 0.5444 |
| gross_win_rate | 0.3638 |
| sharpe_ratio | -10.1136 |
| sortino_ratio | -4.4197 |
| max_drawdown | 0.9516 |
| cagr | -0.8883 |
| net_avg_win | 25.6534 |
| net_avg_loss | -41.0113 |
| avg_hold_time_bars | 13.3507 |
| exposure | 0.5915 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
