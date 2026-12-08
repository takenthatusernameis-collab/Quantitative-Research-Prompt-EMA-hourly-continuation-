# EMA Hourly Continuation — CHILLGUY/USDT P26_200

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 195 |
| net_profit_factor | 0.6547 |
| net_win_rate | 0.4564 |
| gross_profit_factor | 0.8487 |
| gross_win_rate | 0.4564 |
| sharpe_ratio | -2.6021 |
| sortino_ratio | -0.6824 |
| max_drawdown | 0.3777 |
| cagr | -0.2842 |
| net_avg_win | 78.2738 |
| net_avg_loss | -100.3889 |
| avg_hold_time_bars | 35.5846 |
| exposure | 0.5783 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
