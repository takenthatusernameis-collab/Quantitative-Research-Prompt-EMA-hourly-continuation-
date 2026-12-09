# EMA Hourly Continuation — DAO/USDT P26_55

**Symbol:** DAO/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 711 |
| net_profit_factor | 0.2008 |
| net_win_rate | 0.2602 |
| gross_profit_factor | 0.4135 |
| gross_win_rate | 0.2911 |
| sharpe_ratio | -16.6669 |
| sortino_ratio | -8.7260 |
| max_drawdown | 0.9977 |
| cagr | -0.9880 |
| net_avg_win | 13.5491 |
| net_avg_loss | -23.7325 |
| avg_hold_time_bars | 4.2307 |
| exposure | 0.2507 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
