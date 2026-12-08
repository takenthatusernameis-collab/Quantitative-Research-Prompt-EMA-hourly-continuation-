# EMA Hourly Continuation — GODS/USDT P50_200

**Symbol:** GODS/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 208 |
| net_profit_factor | 0.5846 |
| net_win_rate | 0.4567 |
| gross_profit_factor | 0.8638 |
| gross_win_rate | 0.4663 |
| sharpe_ratio | -3.1862 |
| sortino_ratio | -0.8822 |
| max_drawdown | 0.4404 |
| cagr | -0.3376 |
| net_avg_win | 63.8760 |
| net_avg_loss | -91.8631 |
| avg_hold_time_bars | 22.1058 |
| exposure | 0.3832 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
