# EMA Hourly Continuation — TLM/USDT P50_200

**Symbol:** TLM/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.4937 |
| net_win_rate | 0.4164 |
| gross_profit_factor | 0.7658 |
| gross_win_rate | 0.4300 |
| sharpe_ratio | -5.0217 |
| sortino_ratio | -1.6220 |
| max_drawdown | 0.6646 |
| cagr | -0.5409 |
| net_avg_win | 52.6581 |
| net_avg_loss | -76.0945 |
| avg_hold_time_bars | 13.9863 |
| exposure | 0.3387 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
