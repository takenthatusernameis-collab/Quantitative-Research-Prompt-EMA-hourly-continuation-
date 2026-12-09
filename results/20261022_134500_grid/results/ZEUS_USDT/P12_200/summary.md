# EMA Hourly Continuation — ZEUS/USDT P12_200

**Symbol:** ZEUS/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 249 |
| net_profit_factor | 0.5420 |
| net_win_rate | 0.3976 |
| gross_profit_factor | 0.6918 |
| gross_win_rate | 0.3976 |
| sharpe_ratio | -4.3724 |
| sortino_ratio | -1.2988 |
| max_drawdown | 0.5765 |
| cagr | -0.4629 |
| net_avg_win | 68.5227 |
| net_avg_loss | -83.4402 |
| avg_hold_time_bars | 37.2651 |
| exposure | 0.7732 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
