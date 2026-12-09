# EMA Hourly Continuation — TT/USDT P12_100

**Symbol:** TT/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 850 |
| net_profit_factor | 0.4390 |
| net_win_rate | 0.3494 |
| gross_profit_factor | 0.7136 |
| gross_win_rate | 0.3600 |
| sharpe_ratio | -8.9435 |
| sortino_ratio | -3.6618 |
| max_drawdown | 0.9893 |
| cagr | -0.8281 |
| net_avg_win | 26.0363 |
| net_avg_loss | -31.8536 |
| avg_hold_time_bars | 15.1329 |
| exposure | 0.5821 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
