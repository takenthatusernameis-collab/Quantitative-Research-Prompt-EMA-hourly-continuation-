# EMA Hourly Continuation — LYX/USDT P21_89

**Symbol:** LYX/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 479 |
| net_profit_factor | 0.5280 |
| net_win_rate | 0.4092 |
| gross_profit_factor | 0.7260 |
| gross_win_rate | 0.4134 |
| sharpe_ratio | -6.3793 |
| sortino_ratio | -2.6489 |
| max_drawdown | 0.8332 |
| cagr | -0.7181 |
| net_avg_win | 46.9915 |
| net_avg_loss | -61.6429 |
| avg_hold_time_bars | 10.0084 |
| exposure | 0.3995 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
