// 함수(화살표 함수) 객체 생성 후 $에 할당 
const $ = (sel) => document.querySelector(sel);
//function $(sel){
//    return document.querySelector(sel);
//}
//ex) $("sendBtn")하면 return document.querySelector(sel); 가 실행 

$("#sendBtn").addEventListener("click", async () => { //비동기 처리
    const name = $("#name").value.trim();
    //console.log("name", name);
    const age = $("#age").value.trim();  // console.age -> const age 로 수정 (변수 선언 안 돼서 window.age(input 엘리먼트)를 잘못 참조하던 버그)

    const params = new URLSearchParams({name, age}); // 공백,한글이 포함된 경우 자동 인코딩
    const url = `/api/friend?${params.toString()}`;
    //console.log(url);

    $("#result").textContent = "요청 중 ..." //서버에 자료요청 시간이 길어지면 보이는 메세지 

    try{
        const res = await fetch(url, {
            method:"GET",
            headers:{"Accept":"application/json"}
        });

        const data = await res.json(); // 응답 본문을 json으로 파싱해서 js 객체화 

        if(!res.ok || data.ok === false){
            $("#result").innerHTML = `<span class ="error">에러 : ${data.error}</span>`;
            return;   // 추가: 에러일 때 아래 성공 처리 코드가 덮어쓰지 않도록 여기서 종료
        }

        //요청 성공인 경우
        $("#result").innerHTML = `
            <div>이름 : ${data.name}</div>
            <div>나이 : ${data.age}</div>
            <div>연령대 : ${data.age_group}</div>
            <div>메세지 : ${data.message}</div>
        `;
    }catch(err){
        $("#result").innerHTML = `<span class ="error">네트워크 파싱 오류 : ${err}</span>`;
    }
})