# EMA Hourly Continuation — ELA/USDT P8_200

**Symbol:** ELA/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 331 |
| net_profit_factor | 0.4072 |
| net_win_rate | 0.3867 |
| gross_profit_factor | 0.5990 |
| gross_win_rate | 0.3867 |
| sharpe_ratio | -6.0971 |
| sortino_ratio | -2.1088 |
| max_drawdown | 0.7585 |
| cagr | -0.6360 |
| net_avg_win | 40.2182 |
| net_avg_loss | -62.2821 |
| avg_hold_time_bars | 26.7069 |
| exposure | 0.7367 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
