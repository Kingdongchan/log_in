
log_in = []
manage_password = "1111"
while True:
    
    # 회원 정보를 담을 공간 생성

    #회원가입와 로그인 구별하기
    user_want = input("(로그인)/(회원가입)/(종료): ")
    #종료를 선택했다면
    if user_want == "종료":
        print("프로그램을 종료합니다.")
        break
    
    #회원가입을 선택했다면
    
    if user_want == "회원가입":
        #아이디와 비밀번호 입력하기
        print("회원가입하기(취소를 쓰면 전 화면으로 돌아갑니다.)")
        id = input("ID: ")
        pwd = input("password: ")
        pwd_2 = input("re_ password: ")
        
        if id == "취소":
            print("취소합니다.")
            
    
         # pwd와 pwd_2가 같지 안다면 반복
        if pwd != pwd_2:
            print("비밀번호가 같지 않습니다. 다시 확인해주십시오")
            
        # 같다면 long-in상자에 담기    
        else:
            print("축하합니다. 회원가입에 성공하셨습니다.")
            log_in.append({"ID":id, "password":pwd})
                
    

    # 로그인을 선택했다면
   
    elif user_want == "로그인":
        print("로그인하기(취로를 쓰면 전 화면으로 돌아갑니다.)")
        log_id = input("ID: ")
        log_pwd = input("password: ")
        
        if log_id == "취소":
            print("취소합니다.")
            break
        
        #로그인 상장에 있는 것들을 나열
        for i in range(len(log_in)):
            log_in_id = log_in[i]["ID"]
            log_in_pwd = log_in[i]["password"]
           #논리곱을 이용해서 아이디와 페스워드가 맞는지 확인
            if log_id == log_in_id and log_pwd == log_in_pwd:
                print("로그인 완료")
                break
         
            else:
                 print("다시 입력바랍니다.")
                 break
             
    #관리자 옵션     
    if user_want == "관리":
        manage_check = input("비밀번호를 입력하시오: ")
        # 관리자가 맞는지 확인
        if manage_check == manage_password:
            print("확인롼료")
            
            manage_input = input("(회원확인)/(회원삭제)/(비밀번호 변경): ")
            
            #회원확인
            if manage_input == "회원확인":
                print(log_in)
                
            elif manage_input == "회원삭제":
                print(log_in)
                del_ = input("삭제할 회원의 id: ")
                
                for j in range(len(log_in)):
                    member_log_info = log_in[j]["ID"]
                    del_member = log_in[j]
                    if del_ == member_log_info:
                      del  del_member
                      print("회원을 제거했습니다.")
                      break
                  
            # 비밀번호 변경
            elif manage_input == "비밀번호 변경":
                manage_re_password = input("새 비밀번호를 입력하시오: ")
                
                manage_password = manage_re_password
                
        else:
            print("다시 입력하시오.")
            
        