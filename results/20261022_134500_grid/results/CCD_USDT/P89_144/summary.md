# EMA Hourly Continuation — CCD/USDT P89_144

**Symbol:** CCD/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.3367 |
| net_win_rate | 0.4062 |
| gross_profit_factor | 0.7657 |
| gross_win_rate | 0.4271 |
| sharpe_ratio | -5.3775 |
| sortino_ratio | -1.4593 |
| max_drawdown | 0.8528 |
| cagr | -0.5304 |
| net_avg_win | 27.7070 |
| net_avg_loss | -56.3012 |
| avg_hold_time_bars | 7.2786 |
| exposure | 0.1265 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
