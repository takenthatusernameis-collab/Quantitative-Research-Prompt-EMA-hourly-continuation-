# EMA Hourly Continuation — F/USDT P12_89

**Symbol:** F/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 438 |
| net_profit_factor | 0.6039 |
| net_win_rate | 0.4726 |
| gross_profit_factor | 0.9344 |
| gross_win_rate | 0.4840 |
| sharpe_ratio | -4.6631 |
| sortino_ratio | -1.8669 |
| max_drawdown | 0.7105 |
| cagr | -0.5886 |
| net_avg_win | 51.8338 |
| net_avg_loss | -76.9132 |
| avg_hold_time_bars | 14.3059 |
| exposure | 0.5222 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
