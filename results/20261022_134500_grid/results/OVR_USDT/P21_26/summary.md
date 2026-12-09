# EMA Hourly Continuation — OVR/USDT P21_26

**Symbol:** OVR/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 417 |
| net_profit_factor | 0.1025 |
| net_win_rate | 0.2782 |
| gross_profit_factor | 0.4085 |
| gross_win_rate | 0.3645 |
| sharpe_ratio | -14.4173 |
| sortino_ratio | -6.1145 |
| max_drawdown | 0.9914 |
| cagr | -0.9686 |
| net_avg_win | 9.7606 |
| net_avg_loss | -36.6945 |
| avg_hold_time_bars | 3.2158 |
| exposure | 0.1118 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
