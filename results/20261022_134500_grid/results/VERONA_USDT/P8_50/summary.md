# EMA Hourly Continuation — VERONA/USDT P8_50

**Symbol:** VERONA/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 500 |
| net_profit_factor | 0.4641 |
| net_win_rate | 0.4060 |
| gross_profit_factor | 0.7503 |
| gross_win_rate | 0.4200 |
| sharpe_ratio | -7.6522 |
| sortino_ratio | -3.2242 |
| max_drawdown | 0.8956 |
| cagr | -0.8010 |
| net_avg_win | 37.9964 |
| net_avg_loss | -55.9532 |
| avg_hold_time_bars | 9.2560 |
| exposure | 0.3857 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
