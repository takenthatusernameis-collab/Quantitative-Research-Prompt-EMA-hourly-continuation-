# EMA Hourly Continuation — TOKEN/USDT P21_50

**Symbol:** TOKEN/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 546 |
| net_profit_factor | 0.3910 |
| net_win_rate | 0.4158 |
| gross_profit_factor | 0.7516 |
| gross_win_rate | 0.4322 |
| sharpe_ratio | -9.0627 |
| sortino_ratio | -4.0487 |
| max_drawdown | 0.9382 |
| cagr | -0.8684 |
| net_avg_win | 26.5202 |
| net_avg_loss | -48.2704 |
| avg_hold_time_bars | 4.8352 |
| exposure | 0.2200 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
