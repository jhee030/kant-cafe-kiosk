# 카페 키오스크 만들기
# TODO를 1번부터 순서대로 채워 보세요. 자세한 설명은 README.md에 있습니다.

menus = [
    {"id": 1, "name": "☕️아메리카노", "price": 3000},
    {"id": 2, "name": "🥤라떼", "price": 4500},
    {"id": 3, "name": "🍪쿠키", "price": 2500},
    {"id": 4, "name": "🍰케이크", "price": 6500},
]

cart = []  # 주문 내역을 담을 리스트

print("\n===== 카페 키오스크 =====")

# ADDITIONAL 1. 환영 문구 보여주기.
print("\n🎄 Welcome 🎄\n")

# ADDITIONAL 2. 입장하기.
enter = input("입장하시겠습니까?(Y/N): ").upper()
while enter != "Y" and enter != "N":
    print("\nY 또는 N을 정확하게 입력해 주세요.\n")
    enter = input("입장하시겠습니까?(Y/N): ").upper()
    
if enter == "Y":
    print("\n~ 안녕하세요 ~\n")
    # TODO 1. for문으로 menus를 돌면서 메뉴판을 출력하세요.
    print("0. 결제하기")
    for menu in menus:
        print(f"{menu['id']}. {menu['name']} - {menu['price']}원")

    while True:
        choice = int(input("\n메뉴 번호: "))

        # TODO 2. choice가 0이면 반복문을 종료하세요.
        if choice == 0:
            break

        # TODO 3. for문과 if문으로 choice와 id가 같은 메뉴를 찾아 selected에 저장하세요.
        selected = None
        for menu in menus:
            if menu['id'] == choice:
                selected = menu["id"]

        # TODO 4. 메뉴를 찾지 못했다면 "없는 메뉴입니다. 다시 선택해주세요."를 출력하고
        #         메뉴 번호 입력으로 돌아가세요. (힌트: continue)
        if selected is None:
            print("없는 메뉴입니다. 다시 선택해주세요.")
            continue

        # TODO 5. 수량을 입력받으세요.
        #         1보다 작으면 "수량은 1개 이상이어야 합니다."를 출력하고
        #         메뉴 번호 입력으로 돌아가세요.
        num = int(input("수량: "))
        if num < 1:
            print("수량은 1개 이상이어야 합니다.")
            continue

        # TODO 6. 메뉴 이름, 가격, 수량을 딕셔너리로 만들어 cart에 추가하세요.
        #         (힌트: cart.append({"name": ..., "price": ..., "count": ...}))

        # ADD 10. 같은 메뉴를 여러 번 주문하면 영수증에 한 줄로 합쳐서 출력하세요.
        found = None # 방금 고른 내역이 중복되는지 매번 검사한다
        for carts in cart: # 여기선 내가 선택한 번호가 이미 cart 안에 있는지, 즉 같은 메뉴를 주문한 이력이 있는지 확인만.
            if selected == carts['id']: # 같은 메뉴를 주문한 이력이 있으면
                found = carts # found 안에 그 메뉴 아이디를 지닌 내역의 값을 넣는다.
    
        if found is None: # 같은 메뉴를 주문한 이력이 없으면 (이 메뉴를 처음 주문할 때)
            cart.append({"id": menus[selected-1]['id'], "name": menus[selected-1]['name'], "price": menus[selected-1]['price'], "count": num}) # cart에 추가
        else: # fonud가 비어 있지 않다 = 앞에서 중복 메뉴 주문 이력을 담고 있다, 수량만 더해지면 된다
            found['count'] += num # 수량만 더해준다


        

    # TODO 7. cart가 비어 있으면 "주문 내역이 없습니다."를 출력하세요.
    #         비어 있지 않으면 for문으로 영수증을 출력하면서 합계를 계산하세요.
    total_menu_price = 0
    total_all_price = 0

    if len(cart) == 0:
        print("주문 내역이 없습니다.")
    else:
        for menu in cart:
            total_menu_price = menu['price'] * menu['count']
            print(f"\n===🧾 영수증 🧾===\n{menu['name']} x {menu['count']} = {total_menu_price}원")
            total_all_price += total_menu_price
        print(f"\n합계: {total_all_price}원")

    # TODO 8. 합계가 10,000원 이상이면 10% 할인한 뒤 결제 금액을 출력하세요.
    if total_all_price >= 10000:
        print(f"할인: -{int(total_all_price*0.1)}원")
        total_all_price *= 0.9
        print(f"결제 금액: {int(total_all_price)}원")
    else:
        print(f"결제 금액: {total_all_price}원")

else:
    print("\n~ 안녕히 가세요. ~\n")


