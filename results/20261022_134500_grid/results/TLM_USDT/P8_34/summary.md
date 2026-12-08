# EMA Hourly Continuation — TLM/USDT P8_34

**Symbol:** TLM/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 732 |
| net_profit_factor | 0.4165 |
| net_win_rate | 0.4085 |
| gross_profit_factor | 0.7225 |
| gross_win_rate | 0.4290 |
| sharpe_ratio | -9.5035 |
| sortino_ratio | -4.9022 |
| max_drawdown | 0.9651 |
| cagr | -0.9054 |
| net_avg_win | 22.9506 |
| net_avg_loss | -38.0532 |
| avg_hold_time_bars | 6.1038 |
| exposure | 0.3693 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
