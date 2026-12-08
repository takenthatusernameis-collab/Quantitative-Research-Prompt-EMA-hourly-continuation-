# EMA Hourly Continuation — ACS/USDT P89_144

**Symbol:** ACS/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 368 |
| net_profit_factor | 0.2465 |
| net_win_rate | 0.3288 |
| gross_profit_factor | 0.4521 |
| gross_win_rate | 0.3342 |
| sharpe_ratio | -9.9164 |
| sortino_ratio | -3.6462 |
| max_drawdown | 0.9228 |
| cagr | -0.8434 |
| net_avg_win | 24.9537 |
| net_avg_loss | -49.5829 |
| avg_hold_time_bars | 6.1196 |
| exposure | 0.1861 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
