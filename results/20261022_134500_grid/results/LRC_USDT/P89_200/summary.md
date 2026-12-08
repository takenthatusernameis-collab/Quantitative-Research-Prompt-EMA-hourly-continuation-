# EMA Hourly Continuation — LRC/USDT P89_200

**Symbol:** LRC/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 276 |
| net_profit_factor | 0.5701 |
| net_win_rate | 0.4638 |
| gross_profit_factor | 0.9400 |
| gross_win_rate | 0.4710 |
| sharpe_ratio | -4.1899 |
| sortino_ratio | -1.3311 |
| max_drawdown | 0.5918 |
| cagr | -0.4730 |
| net_avg_win | 60.5361 |
| net_avg_loss | -91.8278 |
| avg_hold_time_bars | 9.6812 |
| exposure | 0.2227 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
