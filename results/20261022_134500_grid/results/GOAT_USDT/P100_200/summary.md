# EMA Hourly Continuation — GOAT/USDT P100_200

**Symbol:** GOAT/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 209 |
| net_profit_factor | 0.5025 |
| net_win_rate | 0.4354 |
| gross_profit_factor | 0.7773 |
| gross_win_rate | 0.4450 |
| sharpe_ratio | -3.9767 |
| sortino_ratio | -1.0947 |
| max_drawdown | 0.5232 |
| cagr | -0.4064 |
| net_avg_win | 56.9836 |
| net_avg_loss | -87.4492 |
| avg_hold_time_bars | 10.8038 |
| exposure | 0.1866 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
