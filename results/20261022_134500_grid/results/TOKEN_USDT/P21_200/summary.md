# EMA Hourly Continuation — TOKEN/USDT P21_200

**Symbol:** TOKEN/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.6696 |
| net_win_rate | 0.4893 |
| gross_profit_factor | 0.9769 |
| gross_win_rate | 0.4936 |
| sharpe_ratio | -2.5456 |
| sortino_ratio | -0.7443 |
| max_drawdown | 0.4247 |
| cagr | -0.2959 |
| net_avg_win | 67.8389 |
| net_avg_loss | -97.0513 |
| avg_hold_time_bars | 31.5622 |
| exposure | 0.6128 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
