# EMA Hourly Continuation — CAT/USDT P12_144

**Symbol:** CAT/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 326 |
| net_profit_factor | 0.5466 |
| net_win_rate | 0.4202 |
| gross_profit_factor | 0.7494 |
| gross_win_rate | 0.4233 |
| sharpe_ratio | -4.7204 |
| sortino_ratio | -1.6282 |
| max_drawdown | 0.6621 |
| cagr | -0.5332 |
| net_avg_win | 56.9991 |
| net_avg_loss | -75.5891 |
| avg_hold_time_bars | 23.3221 |
| exposure | 0.6336 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
