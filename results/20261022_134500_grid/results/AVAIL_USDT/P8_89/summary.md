# EMA Hourly Continuation — AVAIL/USDT P8_89

**Symbol:** AVAIL/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 480 |
| net_profit_factor | 0.3875 |
| net_win_rate | 0.3792 |
| gross_profit_factor | 0.6306 |
| gross_win_rate | 0.3875 |
| sharpe_ratio | -8.6728 |
| sortino_ratio | -3.6120 |
| max_drawdown | 0.9176 |
| cagr | -0.8326 |
| net_avg_win | 31.7621 |
| net_avg_loss | -50.0543 |
| avg_hold_time_bars | 14.3271 |
| exposure | 0.5731 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
