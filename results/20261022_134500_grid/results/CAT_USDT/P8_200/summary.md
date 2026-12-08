# EMA Hourly Continuation — CAT/USDT P8_200

**Symbol:** CAT/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 190 |
| net_profit_factor | 0.5892 |
| net_win_rate | 0.4421 |
| gross_profit_factor | 0.7951 |
| gross_win_rate | 0.4474 |
| sharpe_ratio | -3.0177 |
| sortino_ratio | -0.7966 |
| max_drawdown | 0.4135 |
| cagr | -0.3110 |
| net_avg_win | 68.2622 |
| net_avg_loss | -91.8025 |
| avg_hold_time_bars | 52.5211 |
| exposure | 0.8316 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
