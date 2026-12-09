# EMA Hourly Continuation — HFT/USDT P100_144

**Symbol:** HFT/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 301 |
| net_profit_factor | 0.5126 |
| net_win_rate | 0.4518 |
| gross_profit_factor | 0.9266 |
| gross_win_rate | 0.4684 |
| sharpe_ratio | -5.0015 |
| sortino_ratio | -1.6586 |
| max_drawdown | 0.6697 |
| cagr | -0.5490 |
| net_avg_win | 51.5837 |
| net_avg_loss | -82.9432 |
| avg_hold_time_bars | 4.4551 |
| exposure | 0.1108 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
