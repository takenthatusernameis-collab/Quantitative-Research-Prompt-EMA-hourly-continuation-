# EMA Hourly Continuation — DRIFT/USDT P20_55

**Symbol:** DRIFT/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.5738 |
| net_win_rate | 0.4566 |
| gross_profit_factor | 0.9096 |
| gross_win_rate | 0.4655 |
| sharpe_ratio | -5.4500 |
| sortino_ratio | -2.2133 |
| max_drawdown | 0.8028 |
| cagr | -0.6543 |
| net_avg_win | 50.3444 |
| net_avg_loss | -73.7161 |
| avg_hold_time_bars | 6.7216 |
| exposure | 0.2515 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
