"""In các bảng kiểm chứng số học chính xác cho arXiv:2612.44904."""
from fractions import Fraction

from gzipproof_lab import (
    amdahl_ceilings,
    calendar_share,
    leverage,
    naive_lines_per_architecture,
    throughput,
    time_shares,
    wait_over_generating,
    waiting_sensitivity,
)


def pct(fr):
    return f"{float(fr * 100):.2f}%"


def main():
    s = time_shares()
    print("== Chia 171 giờ agent ==")
    print(f"sinh model      35 giờ  {s['generating']}  {pct(s['generating'])}")
    print(f"chờ kiểm chứng ~122 giờ {s['waiting']}  {pct(s['waiting'])}")
    print(f"còn lại (trừ ra) {s['rest_hours']} giờ  {s['rest']}  {pct(s['rest'])}")
    print(f"chờ/sinh = {wait_over_generating()} "
          f"~ {float(wait_over_generating()):.2f}x")

    a = amdahl_ceilings()
    print("\n== Trần Amdahl ==")
    print(f"loại bỏ sinh model : tăng tốc tối đa {a['eliminate_generating']} "
          f"~ {float(a['eliminate_generating']):.3f}x")
    print(f"loại bỏ chờ kiểm   : tăng tốc tối đa {a['eliminate_waiting']} "
          f"~ {float(a['eliminate_waiting']):.3f}x")
    print(f"giảm nửa chờ kiểm tiết kiệm {pct(a['halve_waiting_saves'])} tổng giờ")
    print(f"giảm nửa sinh model tiết kiệm {pct(a['halve_generating_saves'])} tổng giờ")

    lev = leverage()
    print("\n== Đòn bẩy 416 tin nhắn ==")
    print(f"dòng/tin nhắn        {lev['lines_per_message']} "
          f"~ {float(lev['lines_per_message']):.2f}")
    print(f"phút agent/tin nhắn  ~ {float(lev['agent_minutes_per_message']):.2f}")
    print(f"tin nhắn/tuần {lev['messages_per_week']} "
          f"~ {float(lev['messages_per_week']):.2f}; "
          f"/ngày ~ {float(lev['messages_per_day']):.2f}")

    t = throughput()
    print("\n== Năng suất ==")
    print(f"dòng/tuần {t['lines_per_week']}; "
          f"dòng/giờ agent ~ {float(t['lines_per_agent_hour']):.1f}; "
          f"dòng/giờ sinh model ~ {float(t['lines_per_generating_hour']):.1f}")
    print(f"giờ agent/tuần {t['agent_hours_per_week']}; "
          f"/ngày lịch ~ {float(t['agent_hours_per_calendar_day']):.2f}")
    print(f"tỉ lệ thời gian lịch agent hoạt động {calendar_share()} "
          f"{pct(calendar_share())}")
    print(f"dòng/kiến trúc (chia ngây thơ, không phải chi phí biên) "
          f"{naive_lines_per_architecture()}")

    print("\n== Độ nhạy 'about 122' ==")
    for delta in (Fraction(-2), Fraction(-1, 2), Fraction(0),
                  Fraction(1, 2), Fraction(2)):
        share, rest = waiting_sensitivity(delta)
        print(f"lệch {float(delta):+.1f} giờ: chờ {pct(share)}, "
              f"còn lại {float(rest):.1f} giờ")


if __name__ == "__main__":
    main()
