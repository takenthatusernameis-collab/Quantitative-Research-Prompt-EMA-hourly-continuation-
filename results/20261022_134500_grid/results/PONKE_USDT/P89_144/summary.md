# EMA Hourly Continuation — PONKE/USDT P89_144

**Symbol:** PONKE/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 356 |
| net_profit_factor | 0.5355 |
| net_win_rate | 0.4242 |
| gross_profit_factor | 0.8838 |
| gross_win_rate | 0.4326 |
| sharpe_ratio | -5.9219 |
| sortino_ratio | -2.1241 |
| max_drawdown | 0.7657 |
| cagr | -0.6410 |
| net_avg_win | 57.7958 |
| net_avg_loss | -79.4989 |
| avg_hold_time_bars | 5.8708 |
| exposure | 0.1728 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
