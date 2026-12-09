# EMA Hourly Continuation — ZEUS/USDT P12_55

**Symbol:** ZEUS/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 797 |
| net_profit_factor | 0.5521 |
| net_win_rate | 0.3739 |
| gross_profit_factor | 0.8148 |
| gross_win_rate | 0.3752 |
| sharpe_ratio | -10.7427 |
| sortino_ratio | -5.7299 |
| max_drawdown | 0.9795 |
| cagr | -0.9396 |
| net_avg_win | 40.4846 |
| net_avg_loss | -43.7887 |
| avg_hold_time_bars | 5.8369 |
| exposure | 0.3877 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
