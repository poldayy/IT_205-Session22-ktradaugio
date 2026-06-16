import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

logger = logging.getLogger(__name__)


def get_shipping_rate(method, distance):

    logger.info(
        f"Đang tính phí giao hàng cho phương thức {method} với khoảng cách {distance} km"
    )

    if distance <= 0:
        raise ValueError("Distance must be positive")

    if method == "standard":
        base_rate = 15000
    elif method == "express":
        base_rate = 30000
    elif method == "next_day":
        base_rate = 50000
    else:
        base_rate = 20000

    if distance >= 20:
        base_rate += 10000

    return base_rate


def calculate_final_shipping(weight, distance, method):

    if weight < 0:
        raise ValueError("Trọng lượng không được âm")

    base_rate = get_shipping_rate(method, distance)

    total_cost = base_rate + weight * 2000

    logger.warning(
        f"Tổng phí vận chuyển = {total_cost}"
    )

    return total_cost