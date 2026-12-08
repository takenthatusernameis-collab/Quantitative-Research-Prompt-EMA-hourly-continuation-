# EMA Hourly Continuation — TLM/USDT P26_200

**Symbol:** TLM/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 278 |
| net_profit_factor | 0.5199 |
| net_win_rate | 0.4065 |
| gross_profit_factor | 0.7061 |
| gross_win_rate | 0.4065 |
| sharpe_ratio | -4.7231 |
| sortino_ratio | -1.4981 |
| max_drawdown | 0.6353 |
| cagr | -0.5023 |
| net_avg_win | 59.2669 |
| net_avg_loss | -78.0731 |
| avg_hold_time_bars | 22.8273 |
| exposure | 0.5245 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
