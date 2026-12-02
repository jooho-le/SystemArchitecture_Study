"""비즈니스 층: 규칙을 둔다. 퍼시스턴스 층만 부른다."""
from layered import persistence


def list_books():
    return persistence.all_titles()
## 싱크홀 
## business 계층에서 아무런 계산이나 처리를 하지 않고 요청을 Persistence 계층으로 그대로 전달하고 있음


def place_order(req):
    amount = persistence.price_of(req["title"]) * req["qty"]
    amount -= amount * persistence.coupon_rate(req.get("coupon", "")) // 100
    persistence.save_order((req["title"], req["qty"], amount))
    return amount
