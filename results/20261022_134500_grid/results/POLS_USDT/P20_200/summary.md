# EMA Hourly Continuation — POLS/USDT P20_200

**Symbol:** POLS/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 365 |
| net_profit_factor | 0.3866 |
| net_win_rate | 0.3534 |
| gross_profit_factor | 0.5865 |
| gross_win_rate | 0.3644 |
| sharpe_ratio | -7.4173 |
| sortino_ratio | -2.6973 |
| max_drawdown | 0.8327 |
| cagr | -0.7250 |
| net_avg_win | 40.5177 |
| net_avg_loss | -57.2906 |
| avg_hold_time_bars | 19.7151 |
| exposure | 0.5997 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
