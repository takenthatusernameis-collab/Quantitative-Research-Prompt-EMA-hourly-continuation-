# EMA Hourly Continuation — DAO/USDT P144_200

**Symbol:** DAO/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 277 |
| net_profit_factor | 0.1540 |
| net_win_rate | 0.2816 |
| gross_profit_factor | 0.3771 |
| gross_win_rate | 0.2996 |
| sharpe_ratio | -9.8168 |
| sortino_ratio | -3.1820 |
| max_drawdown | 0.8966 |
| cagr | -0.8092 |
| net_avg_win | 20.9164 |
| net_avg_loss | -53.2523 |
| avg_hold_time_bars | 6.0181 |
| exposure | 0.1389 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
