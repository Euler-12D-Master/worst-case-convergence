# Worst-Case Convergence Simulator
![Worst-Case Stress Test Comparison](Worst-Case%20Stress%20Test%20Comparison%20.png)

# Worst-Case Convergence (`natural_conv`)

Simulation comparison showing how `natural_conv` maintains calm convergence without overreaction or wild oscillation under maximum wave, noise, and shock stress.

Designed for environments where values or waveforms spike and fluctuate abruptly—such as time series, signal processing, control, and stress testing—so you can contrast how conventional baselines swing against how `natural_conv` settles steadily.

## Key Highlights

- **Worst-Case (MAX) Tolerance:** Maintains a stable convergence trajectory with zero excess steps even under maximum wave, noise, repeated shock, spike, and ringing conditions.
- **Comparative Stability:** Contrasts against modes that overreact with spikes/fluctuations during shocks, lag behind with tracking delay, or retain oscillation toward the end.
- **Result-Focused Release:** Presents observable behavior under extreme stress inputs rather than exposing internal core implementation details.

## Worst-Case Stress Comparison

- **Bold Sky-Blue Curve (`natural_conv`):** Maintains `0` excess steps and convergence behavior around `2.14` even under peak stress.
- **Baselines (`threshold`, `moving_avg`, `grad_p`):** Exhibit stress-induced instability such as shock overreaction, tracking lag, and late-stage oscillation.

## Included Artifacts

- **Comparison Graph & Visual Dashboard:** Visual comparison of maximum stress inputs and convergence response
- **Baseline & Summary Records:** Observed metrics and summary notes across scenarios

> **Note:** These results illustrate convergence behavior under stress conditions; internal core design and underlying mechanisms are not included in this public release.


---

## Pattern 01: Peak Shaving & Baseline Convergence

* **Summary:** Detects early load precursors, intervenes before saturation, shaves the spike (`4.17` → `2.50`), and converges back to baseline (`2.14`) under noisy/wave conditions.
* **Key Metrics:** Peak reduction from `4.17` to `2.50`, stabilizing around `2.14` after burst/noise disturbance.
* **Applies To:** Load spikes, burst traffic/wave handling, early intervention (`Precursor`), `Peak Shaving` / `Spike Mitigation`, and system `Resilience`.

---

# 최악 조건 수렴 비교 (`natural_conv`)

이 저장소는 최악의 흔들림(파도·노이즈·충격 최대 조건)이 들어왔을 때, 과민 반응이나 출렁임 없이 **평온한 수렴 상태를 유지하는 거동**을 비교해 보여 주는 시뮬레이션 결과물입니다.

시계열·신호·제어·테스트 환경처럼 값이나 파형이 갑자기 튀거나 흔들릴 때, **기존 방식이 얼마나 요동치는지와 `natural_conv`가 얼마나 차분히 가라앉는지** 한눈에 대조할 수 있도록 구성했습니다.

## 한눈에 보는 핵심

- **최악 조건(MAX) 내성:** 파도·노이즈·연타 충격·급등·잔진동을 최대로 걸어 둔 구간에서도 초과스텝 없이 안정적인 수렴 궤도를 유지합니다.
- **비교 우위:** 충격 구간에서 과민 반응(스파이크·요동)하거나, 늦게 따라가며 끌리거나(추종 지연), 끝까지 진동이 남는 방식들과 대비되는 수렴 안정성을 보여 줍니다.
- **결과 중심 공개:** 내부 구현 세부 사항 대신, 최악 스트레스 입력 대비 수렴 결과의 차이만 직관적으로 확인할 수 있게 정리했습니다.

## 최악 조건 스트레스 비교

- **하늘색 굵은 곡선 (`natural_conv`):** 최대 스트레스 조건에서도 초과스텝 `0` 및 기준선(`2.14` 부근) 수렴 거동을 유지합니다.
- **비교 대상 (`threshold`, `moving_avg`, `grad_p`):** 충격 구간 과민 반응, 추종 지연, 후반부 진동 잔류 등 스트레스에 따른 흔들림이 나타납니다.

## 포함 자료

- **비교 그래프 및 시각화 대시보드:** 최악 조건(MAX) 스트레스 입력과 수렴 거동 비교 화면
- **기준선 및 요약 기록:** 시나리오별 관측 지표와 요약 문서

> **참고:** 본 자료는 스트레스 조건에서의 수렴 거동을 보여 주기 위한 시뮬레이션 및 비교 결과이며, 내부 핵심 설계 및 세부 메커니즘은 공개 범위에 포함하지 않습니다.

---

## 패턴 01: 피크 쉐이빙 & 기준선 수렴

* **요약:** 초기 부하 전조를 포착해 한계 도달 전에 개입하고, 스파이크(`4.17` → `2.50`)를 억제한 뒤 노이즈·파도 구간 이후 기준선(`2.14`)으로 수렴시키는 흐름.
* **핵심 수치:** 피크 `4.17` → `2.50` 억제, 폭주/노이즈 구간 이후 `2.14` 부근 수렴.
* **적용 대상:** 부하 피크, 폭주 트래픽/파도 대응, 전조 감지(`Precursor`), 피크 쉐이빙(`Peak Shaving` / `Spike Mitigation`), 시스템 복원력(`Resilience`).
