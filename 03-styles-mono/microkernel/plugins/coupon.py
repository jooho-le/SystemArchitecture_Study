"""쿠폰 플러그인: 코어는 이 파일을 모른다. plugins 폴더에 넣으면 붙는다."""
from microkernel.core import register

COUPONS = {"WELCOME10": 10}


@register
## @register를 통해 쿠폰 할인 함수를 코어의 RULES 목록에 등록 
## 코어는 쿠폰 함수를 직접 지정하지 않아도 등록된 규칙을 실행
def coupon(req, amount):
    return amount - amount * COUPONS.get(req.get("coupon", ""), 0) // 100
