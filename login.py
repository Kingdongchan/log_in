

while True:
    
    # 회원 정보를 담을 공간 생성
    log_in = []

    #회원가입와 로그인 구별하기
    user_want = input("(로그인)/(회원가입)/(종료): ")
    #종료를원한다면
    if user_want == "종료":
        print("프로그램을 종료합니다.")
        break
    
    #회원가입을 선택했다면
    while True:
        if user_want == "회원가입":
            #아이디와 비밀번호 입력하기
            id = input("ID: ")
            pwd = input("password: ")
            pwd_2 = input("re_ password: ")
            
             # pwd와 pwd_2가 같지 안다면 반복
            if pwd != pwd_2:
                print("비밀번호가 같지 않습니다. 다시 확인해주십시오")
            # 같다면 long-in상자에 담기    
            else:
                def log_in_infor(id, pwd):
                    log_in.append({"ID":id, "password":pwd})
                break
            