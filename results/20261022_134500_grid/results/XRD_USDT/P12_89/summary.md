# EMA Hourly Continuation — XRD/USDT P12_89

**Symbol:** XRD/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 382 |
| net_profit_factor | 0.4611 |
| net_win_rate | 0.4162 |
| gross_profit_factor | 0.6951 |
| gross_win_rate | 0.4188 |
| sharpe_ratio | -5.6981 |
| sortino_ratio | -2.1058 |
| max_drawdown | 0.7610 |
| cagr | -0.6416 |
| net_avg_win | 40.6204 |
| net_avg_loss | -62.8089 |
| avg_hold_time_bars | 18.3010 |
| exposure | 0.5826 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
