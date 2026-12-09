# EMA Hourly Continuation — LMWR/USDT P12_200

**Symbol:** LMWR/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.5169 |
| net_win_rate | 0.4295 |
| gross_profit_factor | 0.7612 |
| gross_win_rate | 0.4295 |
| sharpe_ratio | -4.7841 |
| sortino_ratio | -1.5557 |
| max_drawdown | 0.6668 |
| cagr | -0.5303 |
| net_avg_win | 53.9019 |
| net_avg_loss | -78.5166 |
| avg_hold_time_bars | 28.4631 |
| exposure | 0.7068 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
