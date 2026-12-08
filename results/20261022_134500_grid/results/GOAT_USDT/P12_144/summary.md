# EMA Hourly Continuation — GOAT/USDT P12_144

**Symbol:** GOAT/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 214 |
| net_profit_factor | 0.8176 |
| net_win_rate | 0.5280 |
| gross_profit_factor | 1.1098 |
| gross_win_rate | 0.5280 |
| sharpe_ratio | -1.1628 |
| sortino_ratio | -0.3257 |
| max_drawdown | 0.2704 |
| cagr | -0.1439 |
| net_avg_win | 76.6196 |
| net_avg_loss | -104.8473 |
| avg_hold_time_bars | 40.8411 |
| exposure | 0.7224 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
