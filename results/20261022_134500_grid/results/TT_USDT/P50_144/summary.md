# EMA Hourly Continuation — TT/USDT P50_144

**Symbol:** TT/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 817 |
| net_profit_factor | 0.3551 |
| net_win_rate | 0.2999 |
| gross_profit_factor | 0.5874 |
| gross_win_rate | 0.3084 |
| sharpe_ratio | -10.6806 |
| sortino_ratio | -4.3036 |
| max_drawdown | 0.9951 |
| cagr | -0.8771 |
| net_avg_win | 22.3655 |
| net_avg_loss | -26.9739 |
| avg_hold_time_bars | 8.8996 |
| exposure | 0.3290 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
