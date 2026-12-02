"""쿠폰 모듈: 쿠폰 표와 할인 계산을 이 안에 가둔다."""

## 쿠폰 모듈이 쿠폰 데이터와 할인 계산을 모두 책임짐  

_COUPONS = {"WELCOME10": 10}


def discount(code, amount):
    return amount * _COUPONS.get(code, 0) // 100
