# EMA Hourly Continuation — WILD/USDT P12_55

**Symbol:** WILD/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 454 |
| net_profit_factor | 0.5313 |
| net_win_rate | 0.4097 |
| gross_profit_factor | 0.8099 |
| gross_win_rate | 0.4141 |
| sharpe_ratio | -6.6200 |
| sortino_ratio | -2.6786 |
| max_drawdown | 0.8344 |
| cagr | -0.7227 |
| net_avg_win | 50.4262 |
| net_avg_loss | -65.8701 |
| avg_hold_time_bars | 12.9581 |
| exposure | 0.4903 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
