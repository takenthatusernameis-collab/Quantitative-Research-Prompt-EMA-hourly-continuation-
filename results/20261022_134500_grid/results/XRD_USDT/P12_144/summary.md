# EMA Hourly Continuation — XRD/USDT P12_144

**Symbol:** XRD/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 248 |
| net_profit_factor | 0.5227 |
| net_win_rate | 0.4113 |
| gross_profit_factor | 0.7073 |
| gross_win_rate | 0.4113 |
| sharpe_ratio | -4.2367 |
| sortino_ratio | -1.2704 |
| max_drawdown | 0.5951 |
| cagr | -0.4522 |
| net_avg_win | 60.2858 |
| net_avg_loss | -80.5763 |
| avg_hold_time_bars | 34.6694 |
| exposure | 0.7165 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
