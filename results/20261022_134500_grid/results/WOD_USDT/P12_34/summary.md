# EMA Hourly Continuation — WOD/USDT P12_34

**Symbol:** WOD/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 635 |
| net_profit_factor | 0.2956 |
| net_win_rate | 0.4031 |
| gross_profit_factor | 0.8038 |
| gross_win_rate | 0.4331 |
| sharpe_ratio | -10.2440 |
| sortino_ratio | -4.8176 |
| max_drawdown | 0.9722 |
| cagr | -0.9256 |
| net_avg_win | 15.9224 |
| net_avg_loss | -36.3889 |
| avg_hold_time_bars | 4.4142 |
| exposure | 0.2336 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
