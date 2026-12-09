# EMA Hourly Continuation — NAVX/USDT P20_144

**Symbol:** NAVX/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.5061 |
| net_win_rate | 0.4280 |
| gross_profit_factor | 0.7425 |
| gross_win_rate | 0.4321 |
| sharpe_ratio | -4.2095 |
| sortino_ratio | -1.2413 |
| max_drawdown | 0.5773 |
| cagr | -0.4506 |
| net_avg_win | 55.1628 |
| net_avg_loss | -81.5442 |
| avg_hold_time_bars | 28.9177 |
| exposure | 0.5856 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
