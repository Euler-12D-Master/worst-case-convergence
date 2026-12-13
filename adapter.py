from dataclasses import dataclass, field


def step_controller(
    raw_value: float,
    y: float,
    prev_y: float,
    integral: float,
    baseline: float = 2.14,
    cap_soft: float = 2.50,
    max_slope: float = 0.28,
    kp: float = 0.34,
    ki: float = 0.04,
    kd: float = 0.45,
) -> tuple[float, float, float]:
    """
    입력 부하(raw_value)를 받아 2.50 1차 억제 + 기울기 상한 + 댐핑으로
    2.14 기준선 수렴을 유도하는 최소 코어 함수.
    반환: (다음 제어값 next_y, 갱신된 적분값 integral, 실제 적용된 기울기 slope)
    """
    err = baseline - y
    integral = max(-2.0, min(2.0, integral + err * 0.15))
    dy_dt = y - prev_y

    # 비례(P) + 적분(I) - 미분/댐핑(D)
    u = kp * err + ki * integral - kd * dy_dt * 0.55

    # 스파이크가 1차 억제선(2.50)을 넘으면 아래로 누르는 힘 추가
    if raw_value > cap_soft:
        u -= 0.28 * (raw_value - cap_soft)

    # 스텝당 기울기 상한 적용 (급격한 차단/복구 반동 방지)
    desired_step = u * 0.35
    slope = max(-max_slope, min(max_slope, desired_step))

    # 물리/도메인 하한(0 이상) 유지하면서 다음 값 산출
    next_y = max(0.0, y + slope)
    return next_y, integral, slope


DEFAULT_STREAM: list[float] = [
    2.14, 2.16, 2.13, 2.18, 2.25, 2.42,
    3.10, 3.85, 4.17, 3.60, 2.95, 2.55,
    2.32, 2.21, 2.16, 2.15, 2.14, 2.14,
]


@dataclass
class BlankAdapter:
    """
    코어 뼈대 위에 이름표(라벨)와 입력 스트림을 꽂아 쓰는 공란 어댑터.
    빈 문자열("")로 두면 슬롯 형태로 출력되고, 원하는 이름으로 덮어쓸 수 있음.
    """
    input_label: str = ""
    output_label: str = ""
    slope_label: str = ""
    spike_label: str = ""
    converged_label: str = ""
    damping_label: str = ""
    baseline: float = 2.14
    cap_soft: float = 2.50
    max_slope: float = 0.28
    spike_threshold: float = 3.50
    converge_tol: float = 0.04
    stream: list[float] = field(default_factory=lambda: list(DEFAULT_STREAM))

    def _name(self, custom: str, fallback: str) -> str:
        cleaned = custom.strip()
        return cleaned if cleaned else fallback

    def classify_status(self, raw: float, next_y: float) -> str:
        if raw >= self.spike_threshold:
            return self._name(self.spike_label, "[BLANK_SPIKE]")
        if abs(next_y - self.baseline) <= self.converge_tol:
            return self._name(self.converged_label, "[BLANK_CONVERGED]")
        return self._name(self.damping_label, "[BLANK_DAMPING]")

    def run(self, custom_stream: list[float] | None = None) -> None:
        data = custom_stream if custom_stream is not None else self.stream
        in_col = self._name(self.input_label, "IN_SLOT")
        out_col = self._name(self.output_label, "OUT_SLOT")
        slp_col = self._name(self.slope_label, "SLOPE_SLOT")

        y = self.baseline
        prev_y = self.baseline
        integral = 0.0

        print(f"{'STEP':>4} | {in_col:>10} | {out_col:>10} | {slp_col:>10} | 상태")
        print("-" * 66)

        for idx, raw in enumerate(data):
            next_y, integral, slope = step_controller(
                raw_value=raw,
                y=y,
                prev_y=prev_y,
                integral=integral,
                baseline=self.baseline,
                cap_soft=self.cap_soft,
                max_slope=self.max_slope,
            )
            status = self.classify_status(raw, next_y)
            print(f"{idx:>4} | {raw:>10.2f} | {next_y:>10.2f} | {slope:>+10.2f} | {status}")
            prev_y = y
            y = next_y


if __name__ == "__main__":
    print("=== 1) 완전 공란 슬롯 상태 (이름표 미지정) ===")
    blank = BlankAdapter()
    blank.run()

    print("\n=== 2) 이름표 갈아 끼운 상태 (외부 도메인/임의 라벨 주입) ===")
    labeled = BlankAdapter(
        input_label="X_IN",
        output_label="Y_OUT",
        slope_label="DELTA",
        spike_label="상한 초과 완충",
        converged_label="기준선 수렴",
        damping_label="감쇠 진행",
    )
    labeled.run()
