"""Kiểm chứng số học chính xác cho arXiv:2612.44904 (agent chứng minh Gzip).

Chỉ dùng thư viện chuẩn. Mọi tỉ lệ công bố được giữ dạng Fraction để
không mất mát do làm tròn thập phân. Chỉ đọc abstract; không tái lập
chứng minh Isabelle/HOL gốc.
"""
from fractions import Fraction

# --- Số liệu công bố trong abstract ---
LINES = 72_444            # dòng Isabelle: đặc tả + định nghĩa + chứng minh
ARCHITECTURES = 5
WEEKS = 6
MESSAGES = 416            # tin nhắn ngắn của con người
AGENT_HOURS = 171         # giờ agent hoạt động
GENERATING_HOURS = 35     # model đang sinh văn bản
WAITING_HOURS = 122       # "about 122": chờ kiểm chứng chứng minh


def time_shares():
    """Chia 171 giờ agent thành sinh model / chờ kiểm chứng / phần còn lại.

    Abstract chỉ nêu hai thành phần đầu; phần còn lại suy ra bằng phép trừ
    và abstract không giải thích nó là gì.
    """
    rest = AGENT_HOURS - GENERATING_HOURS - WAITING_HOURS
    return {
        "generating": Fraction(GENERATING_HOURS, AGENT_HOURS),
        "waiting": Fraction(WAITING_HOURS, AGENT_HOURS),
        "rest_hours": rest,
        "rest": Fraction(rest, AGENT_HOURS),
    }


def wait_over_generating():
    """Tỉ lệ giờ chờ kiểm chứng trên giờ model sinh văn bản."""
    return Fraction(WAITING_HOURS, GENERATING_HOURS)


def amdahl_ceilings():
    """Giới hạn tăng tốc nếu loại bỏ hoàn toàn từng thành phần thời gian.

    Loại bỏ sinh model (model nhanh vô hạn) chỉ rút 171 giờ xuống 136;
    loại bỏ chờ kiểm chứng rút xuống 49. Nút thắt là kiểm chứng, không
    phải tốc độ sinh văn bản của model.
    """
    return {
        "eliminate_generating": Fraction(
            AGENT_HOURS, AGENT_HOURS - GENERATING_HOURS),
        "eliminate_waiting": Fraction(
            AGENT_HOURS, AGENT_HOURS - WAITING_HOURS),
        "halve_waiting_saves": Fraction(WAITING_HOURS // 2, AGENT_HOURS),
        "halve_generating_saves": Fraction(GENERATING_HOURS, 2 * AGENT_HOURS),
    }


def leverage():
    """Đòn bẩy con người: dòng chứng minh và giờ agent trên mỗi tin nhắn."""
    return {
        "lines_per_message": Fraction(LINES, MESSAGES),
        "agent_minutes_per_message": Fraction(AGENT_HOURS * 60, MESSAGES),
        "generating_minutes_per_message": Fraction(
            GENERATING_HOURS * 60, MESSAGES),
        "messages_per_week": Fraction(MESSAGES, WEEKS),
        "messages_per_day": Fraction(MESSAGES, WEEKS * 7),
    }


def throughput():
    """Năng suất dòng theo các mẫu số thời gian khác nhau."""
    return {
        "lines_per_week": Fraction(LINES, WEEKS),
        "lines_per_agent_hour": Fraction(LINES, AGENT_HOURS),
        "lines_per_generating_hour": Fraction(LINES, GENERATING_HOURS),
        "agent_hours_per_week": Fraction(AGENT_HOURS, WEEKS),
        "agent_hours_per_calendar_day": Fraction(AGENT_HOURS, WEEKS * 7),
    }


def calendar_share():
    """171 giờ agent trên tổng giờ lịch của 6 tuần (6*7*24 = 1.008 giờ).

    Abstract không nêu giờ của con người, nên đây không phải tỉ lệ nỗ lực
    toàn dự án; nó chỉ cho thấy agent hoạt động khoảng 1/6 thời gian lịch.
    """
    return Fraction(AGENT_HOURS, WEEKS * 7 * 24)


def naive_lines_per_architecture():
    """Phép chia ngây thơ 72.444/5 — KHÔNG phải chi phí biên mỗi kiến trúc.

    Một development dùng chung chứng minh cho cả 5 kiến trúc; abstract
    không nêu chi phí thêm kiến trúc thứ sáu hay phần riêng từng kiến
    trúc, nên con số này chỉ để cảnh báo cách đọc sai.
    """
    return Fraction(LINES, ARCHITECTURES)


def waiting_sensitivity(delta_hours):
    """Độ nhạy khi 'about 122' lệch +-delta giờ: (tỉ lệ chờ, giờ còn lại).

    Nếu 122 là làm tròn tới giờ gần nhất, phần còn lại nằm trong
    [13,5; 14,5] giờ; abstract không nêu độ chính xác của 'about'.
    """
    waiting = WAITING_HOURS + delta_hours
    return Fraction(waiting, AGENT_HOURS), AGENT_HOURS - GENERATING_HOURS - waiting
