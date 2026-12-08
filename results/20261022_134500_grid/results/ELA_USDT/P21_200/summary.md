# EMA Hourly Continuation — ELA/USDT P21_200

**Symbol:** ELA/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 284 |
| net_profit_factor | 0.4470 |
| net_win_rate | 0.3908 |
| gross_profit_factor | 0.6406 |
| gross_win_rate | 0.3944 |
| sharpe_ratio | -5.3703 |
| sortino_ratio | -1.7135 |
| max_drawdown | 0.6804 |
| cagr | -0.5651 |
| net_avg_win | 49.5432 |
| net_avg_loss | -71.1144 |
| avg_hold_time_bars | 24.9507 |
| exposure | 0.5905 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
