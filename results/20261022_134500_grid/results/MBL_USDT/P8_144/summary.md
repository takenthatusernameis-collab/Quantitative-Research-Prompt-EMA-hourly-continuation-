# EMA Hourly Continuation — MBL/USDT P8_144

**Symbol:** MBL/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 407 |
| net_profit_factor | 0.3362 |
| net_win_rate | 0.3833 |
| gross_profit_factor | 0.6163 |
| gross_win_rate | 0.3907 |
| sharpe_ratio | -7.9606 |
| sortino_ratio | -3.0356 |
| max_drawdown | 0.8788 |
| cagr | -0.7793 |
| net_avg_win | 28.4433 |
| net_avg_loss | -52.5740 |
| avg_hold_time_bars | 20.2875 |
| exposure | 0.6825 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
