# EMA Hourly Continuation — DAO/USDT P8_12

**Symbol:** DAO/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1282 |
| net_profit_factor | 0.1158 |
| net_win_rate | 0.2192 |
| gross_profit_factor | 0.3622 |
| gross_win_rate | 0.2652 |
| sharpe_ratio | -27.1198 |
| sortino_ratio | -19.4332 |
| max_drawdown | 1.0000 |
| cagr | -1.0000 |
| net_avg_win | 4.6587 |
| net_avg_loss | -11.2978 |
| avg_hold_time_bars | 2.1326 |
| exposure | 0.2278 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
