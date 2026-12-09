# EMA Hourly Continuation — HFT/USDT P21_144

**Symbol:** HFT/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.6568 |
| net_win_rate | 0.4794 |
| gross_profit_factor | 0.9450 |
| gross_win_rate | 0.4825 |
| sharpe_ratio | -3.0680 |
| sortino_ratio | -1.0311 |
| max_drawdown | 0.5006 |
| cagr | -0.3875 |
| net_avg_win | 62.3512 |
| net_avg_loss | -87.4034 |
| avg_hold_time_bars | 20.6222 |
| exposure | 0.5369 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
