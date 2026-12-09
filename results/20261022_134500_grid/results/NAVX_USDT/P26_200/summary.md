# EMA Hourly Continuation — NAVX/USDT P26_200

**Symbol:** NAVX/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 237 |
| net_profit_factor | 0.6522 |
| net_win_rate | 0.4768 |
| gross_profit_factor | 0.9036 |
| gross_win_rate | 0.4810 |
| sharpe_ratio | -2.6710 |
| sortino_ratio | -0.7899 |
| max_drawdown | 0.4804 |
| cagr | -0.3061 |
| net_avg_win | 65.3392 |
| net_avg_loss | -91.3022 |
| avg_hold_time_bars | 28.9030 |
| exposure | 0.5708 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
