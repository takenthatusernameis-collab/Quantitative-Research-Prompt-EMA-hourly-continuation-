# EMA Hourly Continuation — CCD/USDT P21_144

**Symbol:** CCD/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 480 |
| net_profit_factor | 0.4795 |
| net_win_rate | 0.4208 |
| gross_profit_factor | 0.8161 |
| gross_win_rate | 0.4396 |
| sharpe_ratio | -4.5161 |
| sortino_ratio | -1.3646 |
| max_drawdown | 0.8313 |
| cagr | -0.4934 |
| net_avg_win | 37.3980 |
| net_avg_loss | -56.6739 |
| avg_hold_time_bars | 21.9083 |
| exposure | 0.4759 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
