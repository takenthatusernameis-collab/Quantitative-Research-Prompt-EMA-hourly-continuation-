# EMA Hourly Continuation — ACS/USDT P55_144

**Symbol:** ACS/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 379 |
| net_profit_factor | 0.2781 |
| net_win_rate | 0.3456 |
| gross_profit_factor | 0.4754 |
| gross_win_rate | 0.3615 |
| sharpe_ratio | -8.8866 |
| sortino_ratio | -3.3019 |
| max_drawdown | 0.8939 |
| cagr | -0.8030 |
| net_avg_win | 26.2867 |
| net_avg_loss | -49.9300 |
| avg_hold_time_bars | 10.5066 |
| exposure | 0.3291 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
