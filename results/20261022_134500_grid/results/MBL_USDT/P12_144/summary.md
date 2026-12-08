# EMA Hourly Continuation — MBL/USDT P12_144

**Symbol:** MBL/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 415 |
| net_profit_factor | 0.3553 |
| net_win_rate | 0.3735 |
| gross_profit_factor | 0.6302 |
| gross_win_rate | 0.3831 |
| sharpe_ratio | -8.4181 |
| sortino_ratio | -3.2347 |
| max_drawdown | 0.8975 |
| cagr | -0.8057 |
| net_avg_win | 31.8482 |
| net_avg_loss | -53.4448 |
| avg_hold_time_bars | 17.9036 |
| exposure | 0.6141 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
