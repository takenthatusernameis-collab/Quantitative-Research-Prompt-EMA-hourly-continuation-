# EMA Hourly Continuation — CCD/USDT P12_21

**Symbol:** CCD/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1133 |
| net_profit_factor | 0.0874 |
| net_win_rate | 0.3019 |
| gross_profit_factor | 0.6710 |
| gross_win_rate | 0.3822 |
| sharpe_ratio | -15.9552 |
| sortino_ratio | -7.8942 |
| max_drawdown | 1.0000 |
| cagr | -0.9884 |
| net_avg_win | 2.8002 |
| net_avg_loss | -13.8528 |
| avg_hold_time_bars | 3.5234 |
| exposure | 0.1806 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
