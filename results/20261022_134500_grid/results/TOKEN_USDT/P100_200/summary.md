# EMA Hourly Continuation — TOKEN/USDT P100_200

**Symbol:** TOKEN/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 236 |
| net_profit_factor | 0.5927 |
| net_win_rate | 0.4661 |
| gross_profit_factor | 0.9067 |
| gross_win_rate | 0.4703 |
| sharpe_ratio | -3.4846 |
| sortino_ratio | -1.0241 |
| max_drawdown | 0.5550 |
| cagr | -0.3878 |
| net_avg_win | 64.7520 |
| net_avg_loss | -95.3720 |
| avg_hold_time_bars | 9.6229 |
| exposure | 0.1893 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
