# EMA Hourly Continuation — PONKE/USDT P50_89

**Symbol:** PONKE/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 486 |
| net_profit_factor | 0.4502 |
| net_win_rate | 0.3971 |
| gross_profit_factor | 0.7871 |
| gross_win_rate | 0.4053 |
| sharpe_ratio | -8.3634 |
| sortino_ratio | -3.5191 |
| max_drawdown | 0.9050 |
| cagr | -0.8170 |
| net_avg_win | 38.3567 |
| net_avg_loss | -56.1258 |
| avg_hold_time_bars | 4.0267 |
| exposure | 0.1618 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
