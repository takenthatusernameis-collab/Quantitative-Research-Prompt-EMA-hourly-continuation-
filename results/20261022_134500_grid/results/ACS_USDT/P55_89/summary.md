# EMA Hourly Continuation — ACS/USDT P55_89

**Symbol:** ACS/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 487 |
| net_profit_factor | 0.1969 |
| net_win_rate | 0.3162 |
| gross_profit_factor | 0.3853 |
| gross_win_rate | 0.3491 |
| sharpe_ratio | -11.9021 |
| sortino_ratio | -5.0476 |
| max_drawdown | 0.9719 |
| cagr | -0.9247 |
| net_avg_win | 15.4694 |
| net_avg_loss | -36.3394 |
| avg_hold_time_bars | 6.1376 |
| exposure | 0.2470 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
