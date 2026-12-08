# EMA Hourly Continuation — MAVIA/USDT P50_144

**Symbol:** MAVIA/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 310 |
| net_profit_factor | 0.5176 |
| net_win_rate | 0.4387 |
| gross_profit_factor | 0.8095 |
| gross_win_rate | 0.4516 |
| sharpe_ratio | -4.7075 |
| sortino_ratio | -1.5917 |
| max_drawdown | 0.6424 |
| cagr | -0.5280 |
| net_avg_win | 50.6789 |
| net_avg_loss | -76.5291 |
| avg_hold_time_bars | 10.7710 |
| exposure | 0.2782 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
