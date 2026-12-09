# EMA Hourly Continuation — KLV/USDT P12_200

**Symbol:** KLV/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 153 |
| net_profit_factor | 0.5517 |
| net_win_rate | 0.4379 |
| gross_profit_factor | 0.7794 |
| gross_win_rate | 0.4510 |
| sharpe_ratio | -2.8998 |
| sortino_ratio | -0.6843 |
| max_drawdown | 0.4026 |
| cagr | -0.2788 |
| net_avg_win | 66.2872 |
| net_avg_loss | -93.6038 |
| avg_hold_time_bars | 60.1961 |
| exposure | 0.7675 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
