# EMA Hourly Continuation — DRIFT/USDT P12_200

**Symbol:** DRIFT/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 139 |
| net_profit_factor | 0.9667 |
| net_win_rate | 0.5396 |
| gross_profit_factor | 1.2690 |
| gross_win_rate | 0.5612 |
| sharpe_ratio | -0.1186 |
| sortino_ratio | -0.0273 |
| max_drawdown | 0.1666 |
| cagr | -0.0170 |
| net_avg_win | 89.8502 |
| net_avg_loss | -108.9236 |
| avg_hold_time_bars | 67.5108 |
| exposure | 0.7820 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
