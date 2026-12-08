# EMA Hourly Continuation — COW/USDT P12_144

**Symbol:** COW/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 259 |
| net_profit_factor | 0.9191 |
| net_win_rate | 0.5405 |
| gross_profit_factor | 1.2495 |
| gross_win_rate | 0.5560 |
| sharpe_ratio | -0.4931 |
| sortino_ratio | -0.1537 |
| max_drawdown | 0.1468 |
| cagr | -0.0745 |
| net_avg_win | 82.2060 |
| net_avg_loss | -105.2301 |
| avg_hold_time_bars | 30.7259 |
| exposure | 0.6578 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
