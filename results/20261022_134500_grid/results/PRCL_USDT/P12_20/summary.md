# EMA Hourly Continuation — PRCL/USDT P12_20

**Symbol:** PRCL/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 844 |
| net_profit_factor | 0.4324 |
| net_win_rate | 0.3886 |
| gross_profit_factor | 0.8905 |
| gross_win_rate | 0.4242 |
| sharpe_ratio | -12.9370 |
| sortino_ratio | -7.1938 |
| max_drawdown | 0.9930 |
| cagr | -0.9725 |
| net_avg_win | 23.0613 |
| net_avg_loss | -33.9035 |
| avg_hold_time_bars | 2.5012 |
| exposure | 0.1745 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
