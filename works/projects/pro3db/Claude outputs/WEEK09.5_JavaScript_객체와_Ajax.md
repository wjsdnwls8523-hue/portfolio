> ⚠️ **이 문서의 `📂` `📍` 표시와 아래 메모·파일 색인은 정리용 참고입니다. 네이버 블로그에 올릴 때는 지우세요.**
> - `📂`은 "이 코드가 어느 파일의 것인지", `📍`은 "그 파일의 몇 행인지"를 적은 **개인용 태그**예요. 코드 블록이 원본 그대로인지, 골라서 줄인 건지도 `📂` 줄에 적었습니다.
> - 이번에도 코드를 붙여 넣어 주셔서 폴더 이름은 확인하지 못했어요. 파일 이름만 적었고, 행 번호는 붙여 넣어 주신 텍스트 기준입니다.
> - js16의 `person3`에 **본명과 나이, 거주지로 보이는 값**(이름, `25`, `전주`)이 들어 있어서, 글에서는 이름만 `피터`로 바꿨어요. 나이와 지역도 지우고 싶으시면 코드 블록에서 바꿔 주세요.
> - 모든 코드를 Chromium으로 직접 실행해서 결과를 확인했습니다. 데이터 파일을 `fetch` / `XMLHttpRequest`로 읽는 코드는 **웹 서버 위에서** 돌려야 하는데, 저는 Python 정적 웹 서버(`http.server`)로 확인했어요. `axios`는 CDN이 막혀서 같은 라이브러리를 로컬로 불러 확인했습니다 (글의 코드는 원문 그대로 CDN 주소).
> - **"오늘의 삽질"은 직접 겪은 일이 아니라, 코드를 읽고 실행해 보고 발견한 것**이에요. **"🐸 느낀 점"** 도 코드를 보고 쓴 초안이니 실제와 다르면 고쳐 쓰세요.
> - `js18.py`, `sangpum.py`는 이름은 `.py`지만 **내용이 JSON**이에요. 글에서도 그 점을 짚었습니다.

> 📂 **파일 → 글의 어느 부분 → 한 줄 역할** (나만 보는 색인)
>
> | 글의 부분 | 파일 | 한 줄 역할 |
> |---|---|---|
> | 01 | `js16class.html` | 객체를 만드는 3가지 방법 (`new Object()` / 생성자 함수 / 객체 literal) |
> | 01 | `js17object.html` | 객체 안에 객체·배열·메소드를 넣은 "주문 정보" |
> | 02 | `js18ajax_origon.html` | `XMLHttpRequest`로 GET / POST 보내기 |
> | 02 | `js18.py` | 서버가 돌려준다고 가정한 JSON 응답 (내용은 JSON) |
> | 03 | `js19ajax.html` | `XMLHttpRequest`로 JSON, CSV 파일 읽어 출력 |
> | 03 | `sangpum.json`, `sangpum.csv` | `js19`, `js20`이 읽는 데이터 파일 |
> | 04 | `js20ajax_real.html` | `fetch().then`, `async/await fetch`, `axios` 세 가지 비교 |
> | 05 | `js21ajax.html` | `async fetch` / `axios`로 읽어 필터·정렬·합계 table 출력 |
> | 05 | `sangpum.py` | `js21`이 읽는 데이터 (내용은 JSON, 4건) |
> | 06 | `js_ajax_quiz.html` | 로그인 확인 후 고객 목록을 읽어 table 출력 |
> | 06 | `gogekdata.json` | 고객 6명 데이터 |

---

# WEEK 09.5 — JavaScript 객체와 Ajax: 데이터를 묶고, 화면을 새로고침 없이 갱신하기

안녕하세요, 개구리연구소장 피터입니다 🐸

WEEK 09에서는 JavaScript로 화면을 움직여 봤죠. 그런데 거기까지는 값이 전부 코드 안에 있었어요. 이번 사이사이 회차(09.5)는 두 가지를 다룹니다. 하나는 **관련된 데이터와 기능을 하나로 묶는 객체**, 다른 하나는 **서버나 파일에서 데이터를 받아 와서 화면을 새로고침 없이 바꾸는 Ajax**예요. 특히 같은 일을 세 번에 걸쳐 점점 다르게 짜는 과정(`XMLHttpRequest` → `fetch` → `axios`)이 제일 재밌었습니다 ㅋㅋㅋ

## 이번 주에 다룬 것들

- 객체 생성 3가지: `new Object()`, 생성자 함수, 객체 literal
- 객체 안에 객체·배열·메소드를 넣고 `this`로 접근하기
- Ajax의 개념과 `XMLHttpRequest`(GET / POST, `readyState`, `status`)
- JSON과 CSV 파일 읽기: `JSON.parse`, `split`
- `fetch` + `then`, `async` / `await`, `axios`
- `try` / `catch` / `finally`, 배열 `filter` / `sort`, `toLocaleString()`
- 로그인 확인 + `fetch`로 고객 목록을 읽어 table 출력

---

## 01. 객체 — 관련된 데이터와 기능을 하나로

객체(object)는 **데이터(속성)와 기능(메소드)을 하나로 묶은 것**이에요. js16 파일에 이런 설명이 적혀 있었습니다.

> 클래스는 객체를 만들기 위한 설계도이고, 객체는 클래스를 이용해 실제로 생성한 데이터와 기능의 묶음이다. (`class` → 설계도, `object` → 설계도로 만든 실제 대상)

"설계도와 실제 물건"으로 보면 쉽다고 하는데, 그 객체를 만드는 방법이 JavaScript에는 여러 가지 있었어요.

### 객체를 만드는 세 가지 방법

> 📂 **js16class.html** — 원본 13~65행에서 골라 줄인 것 (`str += ...` 출력 부분은 생략)

```javascript
// 1. new Object()로 만들고 속성을 하나씩 추가
let person1 = new Object();
person1.irum = "한가해";                 // 멤버 필드(속성)
person1.nai = 33;
person1.juso = "서울";
person1.info = function () {            // 멤버 메소드
    return `${this.irum}님의 나이는 ${this.nai}살, 사는 곳은 ${this.juso}`;
}

// 2. 생성자 함수 - 같은 모양의 객체를 여러 개 찍어낼 때
function Person(irum, nai, juso) {
    this.irum = irum;
    this.nai = nai;
    this.juso = juso;
    this.info = function () {
        return `${this.irum}씨의 나이는 ${this.nai}세, 사는 곳은? ${this.juso}`;
    }
}
let person2 = new Person("김칫국", 30, "전주");

// 3. 객체 literal - { } 안에 바로 적기
let person3 = {
    irum: "피터",                        // 원본의 본명은 피터로 바꿈
    nai: 25,
    juso: "전주",
    info: function () {
        return `${this.irum}씨의 나이는 ${this.nai}세, 사는 곳은? ${this.juso}`;
    }
}
```
> 📍 줄 위치: js16class.html `new Object()` 13행 / 속성 16~18행 / `info` 21~23행 / 생성자 `Person` 31~42행 / `new Person` 43행 / 객체 literal `person3` 54~65행 / 출력 `innerHTML` 73행

실행해 보니 세 방법이 만든 객체는 모두 같은 모양으로 `info()` 결과를 돌려줬어요. 방법만 다른 거죠.

| 방법 | 코드 모양 | 잘 맞는 때 |
|---|---|---|
| 1) `new Object()` | 빈 객체를 만들고 `객체.속성 = 값`을 하나씩 | 속성을 나중에 하나씩 추가할 때 |
| 2) 생성자 함수 | `function Person(...) { this.irum = ... }` + `new Person(...)` | **같은 모양의 객체를 여러 개** 만들 때 |
| 3) 객체 literal | `{ irum: "...", nai: 25 }` | **한 번만** 쓰는 객체를 간단히 만들 때 |

### 🔧 `this`는 무슨 역할일까?

세 방법 모두 `info` 안에서 `this.irum`처럼 **`this`** 를 썼어요. `this`는 "지금 이 메소드를 부른 **그 객체 자신**"입니다.

| 코드 | `this`가 가리키는 것 |
|---|---|
| `person1.info()` | `person1` |
| 생성자 안의 `this.irum = irum` | **지금 만들어지는 새 객체** (`new`가 만들어 줌) |
| `person3.info()` | `person3` |

그래서 `Person`이라는 같은 설계도로 만든 `person2`가 `this.irum`으로 자기 이름을 읽을 수 있는 거예요. 설계도(생성자)는 하나인데 객체마다 값이 다르다는 게 "클래스는 설계도"라는 설명과 이어졌습니다.

### 객체 안에 객체와 배열 넣기 — 주문 정보

> 📂 **js17object.html** — 원본 9~54행에서 골라 줄인 것

```javascript
// 주문 객체: 객체 안에 객체(customer)와 배열(products), 메소드(getTotal)
const order = {
    orderNo: "a1001",
    customer: {                                      // 객체 안의 객체
        name: "고릴라",
        tel: "010-1111-1234",
    },
    products: [                                      // 객체 안의 배열 (요소가 객체)
        {name: "노트북", price: 2345000, qty: 1},
        {name: "말랑이", price: 10000,   qty: 3},
        {name: "컵라면", price: 2000,    qty: 5},
    ],
    getTotal: function () {                          // 총 주문 금액 계산
        let total = 0;
        this.products.forEach(pro => {
            total += pro.price * pro.qty;
        });
        return total;
    }
};

function showOrder() {
    let str = "";
    str += `<h3>주문번호 : ${order.orderNo}</h3>`;
    str += `고객명 : ${order.customer.name}<br>`;    // 객체.객체.속성
    order.products.forEach(product => {
        str += `상품명 :${product.name} 금액 :${product.price * product.qty}원<br>`;
    });
    str += `<h3>총 주문 금액 : ${order.getTotal()}원</h3>`;
    document.querySelector("#result").innerHTML = str;
}
```
> 📍 줄 위치: js17object.html `order` 9~32행 / `customer` 11~15행 / `products` 16~20행 / `getTotal` 23~30행 / `showOrder` 33행~ / `forEach` 39행 / `innerHTML` 54행

주문 정보 보기 버튼을 누르니까 총 주문 금액이 **2,385,000원**으로 나왔어요. (2,345,000 + 30,000 + 10,000이 맞아요.)

| 접근 | 코드 | 결과 |
|---|---|---|
| 속성 | `order.orderNo` | `a1001` |
| 안쪽 객체의 속성 | `order.customer.name` | `고릴라` |
| 배열의 요소의 속성 | `order.products[0].price` | `2345000` |
| 메소드 | `order.getTotal()` | `2385000` |

WEEK 09에서 배운 `forEach`와 arrow function이 여기서 그대로 다시 쓰였죠. `getTotal` 안의 `this.products`는 `order.getTotal()`처럼 **`order`가 불렀기 때문에** `order.products`를 가리켜요.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **생성자 안의 함수는 객체마다 따로 만들어진다.** js16의 `Person`은 `this.info = function(){...}`로 메소드를 만드는데, `new Person`을 할 때마다 그 함수가 **새로 만들어져요.** 두 객체를 만들어 `p1.info === p2.info`를 비교하니 `false`였습니다. 객체가 수천 개가 되면 낭비일 수 있어서, `class`나 `prototype`으로 메소드를 공유하는 방법은 따로 있어요.
- **콜백 안에서 `this`를 쓰면 arrow function이 달라진다.** `getTotal`의 콜백(25행)은 `this`를 쓰지 않아서 문제가 없지만, 같은 자리에 `function(pro){...}`를 쓰고 그 안에서 `this.products`를 쓰면 `this`가 바깥 객체를 가리키지 않아 `TypeError`가 났어요 (따로 작은 예제로 확인). **arrow function은 바깥의 `this`를 이어받는다**는 차이가 있었습니다.
- **주석의 오타.** js16의 `맴ㅂ 필드`, `now object()`는 주석이라 실행에는 영향이 없지만, `new Object()`와 "멤버 필드"를 적으려던 걸로 읽었어요.

**🐸 느낀 점**: 주문번호, 고객, 상품 목록, 총액 계산을 `order` 하나에 다 담으니까 "객체를 만드는 가장 큰 이유는 **서로 관련 있는 여러 데이터와 기능을 하나로 묶어서 관리하기**"라는 js17의 제목이 이해됐어요. SQL의 테이블 한 행을 묶어서 가져오던 `data[0]` 방식과 비교하면, 이름(`order.customer.name`)으로 꺼낼 수 있어서 훨씬 읽기 쉬웠습니다.

---

## 02. Ajax의 시작 — XMLHttpRequest로 GET / POST 보내기

**Ajax**는 페이지를 새로고침하지 않고, 브라우저가 **뒤에서 서버와 데이터를 주고받아** 화면의 일부만 바꾸는 방식이에요. 이때 서버와 통신하는 가장 오래된 도구가 `XMLHttpRequest`입니다.

> 📂 **js18ajax_origon.html** — 원본 12~45행 (GET 부분, 주석 일부 생략)

```javascript
let xhr;
function getFunc() {
    const irum = frm.name.value;           // form에서 값 읽기
    const nai = frm.age.value;

    xhr = new XMLHttpRequest();            // 서버와 비동기 통신을 하는 객체

    let fname = "js18.py?irum=" + irum + "&nai=" + nai;   // 주소 뒤에 ?변수=값&변수=값
    xhr.open("GET", fname, true);          // 방식, 주소, 비동기 여부(true: 비동기)

    xhr.onreadystatechange = function () {      // 통신 상태가 바뀔 때마다 실행
        if (xhr.readyState === 4 && xhr.status === 200) {   // 끝났고(4) 성공(200)이면
            process1();
        }
    }
    xhr.send();                            // 실제로 요청 보내기
}
function process1() {
    document.querySelector("#show").innerText = xhr.responseText;   // 응답 본문을 문자열로
}
```
> 📍 줄 위치: js18ajax_origon.html `xhr` 12행 / `getFunc` 13행 / `new XMLHttpRequest` 18행 / `fname` 22행 / `xhr.open` 24행 / `onreadystatechange` 26행 / 조건 33행 / `xhr.send()` 38행 / `process1` 42~45행

이 코드를 버튼으로 눌러 실행하면 GET 요청이 `js18.py?irum=tom&nai=33` 주소로 나갔고, 화면에는 아래 JSON 문자열이 그대로 찍혔어요.

> 📂 **js18.py** — 전체 (내용은 JSON)

```json
{
    "status":"success",
    "name":"tom",
    "age":"33",
    "message":"WAS이면 사용자 정보를 받아 프로그래밍해서 결과를 json으로 넘길 수 있음"
}
```
> 📍 줄 위치: js18.py 1~6행

### 🔧 `XMLHttpRequest` 코드, 각 줄은 무슨 역할?

| 코드 | 역할 |
|---|---|
| `new XMLHttpRequest()` | 서버와 **비동기로** 대화할 통신 객체를 만듦 |
| `xhr.open("GET", 주소, true)` | **어떻게(GET), 어디로(주소), 비동기로(true)** 보낼지 지정. 아직 보내지는 않음 |
| `xhr.onreadystatechange = 함수` | 통신 상태가 바뀔 때마다 부를 **핸들러** 연결 |
| `xhr.send()` | 요청을 **실제로 전송** |
| `xhr.responseText` | 서버가 돌려준 본문을 **문자열**로 받은 것 |

`readyState`와 `status`는 이렇게 읽으면 돼요.

| 값 | 의미 |
|---|---|
| `readyState` 0 | 요청 객체만 만들어짐 (`UNSENT`) |
| `readyState` 1 | `open()`을 부른 상태 (`OPENED`) |
| `readyState` 2 | 응답 header를 받음 |
| `readyState` 3 | 본문을 받는 중 |
| `readyState` **4** | **통신 완료** |
| `status` **200** | 성공 |
| `status` 404 | 그 주소의 파일이 없음 |

### POST는 왜 실습이 안 됐을까

> 📂 **js18ajax_origon.html** — 원본 48~74행 (POST 부분, 주석 일부 생략)

```javascript
function postFunc() {   // 현재 실습 불가 - live server를 쓰기 때문
    const irum = frm.name.value;
    const nai = frm.age.value;

    xhr = new XMLHttpRequest();
    let fname = "js18.py";
    xhr.open("POST", fname, true);

    xhr.onreadystatechange = function () {
        if (xhr.readyState === 4 && xhr.status === 200) {
            process2();
        }
    }
    xhr.setRequestHeader("Content-Type", "application/x-www-form-urlencoded");
    xhr.send("irum=" + irum + "&nai=", nai);      // ← 쉼표가 있다!
}
function process2() {
    alert(xhr.responseText);
}   // post 방식은 받을 수 없다.
```
> 📍 줄 위치: js18ajax_origon.html `postFunc` 48행 / `xhr.open("POST"...)` 59행 / `setRequestHeader` 67행 / `xhr.send(...)` 68행 / `process2` 72~74행

원본 주석대로 POST는 받을 수 없었는데, 이유를 두 가지로 나눠서 확인했어요.

| 원인 | 확인한 것 |
|---|---|
| 서버가 POST를 처리하지 못함 | 정적 웹 서버로 요청을 보내니 `xhr.status`가 **501**이 나왔고, 200이 아니라서 `process2()`가 호출되지 않음 |
| `send` 인자에 쉼표 | 68행 `xhr.send("irum="+irum+"&nai=", nai)`는 `send`에 **인자 두 개**를 넘기는 모양. 실제로 전송된 body는 `irum=tom&nai=` 로, **나이 값이 빠져 있음** |

서버가 처리해 주는 환경(WEB 서버나 CGI)이라면 200이 와야 하는데, 인자 쉼표를 `+`로 바꿔 `"irum=" + irum + "&nai=" + nai`로 써야 값이 제대로 가요.

그리고 WEEK 08에서 만든 서버와 연결해 보면, GET은 `QUERY_STRING`, POST는 `stdin`으로 값을 읽던 그 구조예요. 이번에는 **브라우저가 form 없이 JavaScript로** 같은 요청을 보낸 거였습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`.py`인데 JSON이다.** `js18.py`는 이름만 Python이고 내용은 JSON 텍스트예요. 정적 서버는 파일을 **그대로** 돌려주니까 `?irum=tom&nai=33`이 붙어도 응답은 항상 똑같았습니다. 주석처럼 "WAS가 사용자 정보를 받아 프로그래밍해서 json으로 넘기는" 건 WEEK 08에서 만든 CGI 같은 서버가 있어야 해요.
- **`xhr`를 전역 변수로 쓴다.** 12행 `let xhr;`을 모든 함수가 같이 써서, 버튼을 연속으로 누르면 이전 요청의 `xhr`를 덮어쓸 수 있어요. 함수 안에서 `const xhr = ...`로 만드는 방식(js19)이 안전합니다.

**🐸 느낀 점**: `readyState === 4 && status === 200`이라는 조건이 길어서 처음엔 외우듯이 썼는데, 코드로 `status`가 501일 때 `process2()`가 호출되지 않는 걸 보니 "**200이 아니면 아무 일도 안 일어난다**"는 게 몸으로 이해됐어요. 에러가 안 나고 조용히 아무것도 안 하는 게 제일 찾기 어렵더라고요.

---

## 03. JSON과 CSV 읽기 — 서버가 아닌 파일에서 데이터 받아 오기

`XMLHttpRequest`로 이번에는 **데이터 파일**을 읽었어요. 같은 상품 데이터를 JSON과 CSV 두 가지 형식으로 읽어서 비교했습니다.

> 📂 **sangpum.json** (전체) / **sangpum.csv** (전체)

```json
[
    {"code":"1","sang":"안경"},
    {"code":"2","sang":"가방"}
]
```
```text
10,핸드크림
20,칫솔
```
> 📍 줄 위치: sangpum.json 1~4행 / sangpum.csv 1~2행 (끝에 빈 줄)

> 📂 **js19ajax.html** — 원본 12~34행 (JSON 부분)

```javascript
function funcJson() {
    let xhr = new XMLHttpRequest();                 // 함수 안에서 만들어 요청마다 따로 씀
    xhr.open("GET", "sangpum.json", true);
    xhr.onreadystatechange = function () {
        if (xhr.readyState === 4 && xhr.status === 200) {
            // responseText는 "JS 객체 모양의 문자열"
            let data = JSON.parse(xhr.responseText);   // 문자열 → 진짜 JS 객체
            alert(typeof(data));                       // object

            let output = "JSON 반환 결과<br>";
            for (let i = 0; i < data.length; i++) {
                output += data[i].code + "&nbsp;&nbsp;&nbsp;" + data[i].sang + "<br>";
            }
            document.querySelector("#result").innerHTML = output;
        } else {
            document.querySelector("#result").innerText = "로딩실패:" + xhr.status;
        }
    }
    xhr.send()
}
```
> 📍 줄 위치: js19ajax.html `funcJson` 12~34행 / `open` 14행 / 상태 조건 16행 / `JSON.parse` 19행 / `typeof` 20행 / 반복 24~26행 / `innerHTML` 28행 / `else` 29~31행

> 📂 **js19ajax.html** — 원본 35~62행 (CSV 부분)

```javascript
function funcCsv() {
    let xhr = new XMLHttpRequest();
    xhr.open("GET", "sangpum.csv", true);
    xhr.onreadystatechange = function () {
        if (xhr.readyState === 4 && xhr.status === 200) {
            let data = xhr.responseText.trim();          // 앞뒤 공백·줄바꿈 제거
            let lines = data.split("\n");                // 행 단위로 분리
            let output = "CSV 반환 결과<br>";
            for (let i = 0; i < lines.length; i++) {
                if (lines[i] !== "") {                   // 예: "10,핸드크림"
                    let parts = lines[i].split(",");     // 열 단위로 분리
                    output += "코드는" + parts[0] + ", 상품명은" + parts[1] + "<br>";
                }
            }
            document.querySelector("#result").innerHTML = output;
        }
    }
    xhr.send()
}
```
> 📍 줄 위치: js19ajax.html `funcCsv` 35행 / `open` 37행 / `trim` 40행 / 행 분리 `split("\n")` 42행 / 열 분리 `split(",")` 47행 / 출력 50행 / `innerHTML` 56행

| 구분 | JSON | CSV |
|---|---|---|
| 모양 | `{"code":"1","sang":"안경"}` (이름 붙은 값) | `10,핸드크림` (쉼표로 나눈 줄) |
| 읽는 법 | `JSON.parse()` 한 번 | `split("\n")` → `split(",")` 두 번 직접 |
| 꺼내는 법 | `data[i].code` (이름으로) | `parts[0]` (번호로) |
| 결과 | 진짜 객체 (`typeof` → `object`) | 문자열을 직접 쪼갠 것 |

`JSON.parse`로 바꾸기 전의 `responseText`는 "JS 객체처럼 **생긴** 문자열"이고, 바꾼 뒤에 `typeof`를 찍으면 `object`로 나왔어요. 서버가 보내는 건 항상 **문자열**이고, 그걸 쓸 수 있게 만드는 게 `JSON.parse`라는 걸 이 한 줄로 확인했습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`else`가 완료 전에도 실행된다.** `onreadystatechange`는 `readyState`가 2, 3, 4가 될 때 **각각** 불려요. 그런데 `else` 쪽이 "4가 아닌 모든 경우"라서, 통신이 끝나기 전에 `로딩실패:200`이 두 번 화면에 쓰였다가 마지막에 정상 결과로 덮어써졌어요. 화면 변화를 기록해서 직접 확인했습니다 (`로딩실패:200`, `로딩실패:200`, 결과). 아주 빨라서 눈에는 안 보이지만, 느린 서버라면 깜빡일 수 있어요. 실패 처리는 `readyState === 4`일 때만 하도록 안쪽에 `if`를 하나 더 두는 게 맞습니다.
- **`file://`로 열면 못 읽는다.** 파일을 더블클릭해서 `file:///...js19ajax.html`로 열고 JSON 읽기를 눌렀더니 `로딩실패:0`이 나왔어요. `status`가 `0`이라는 건 서버까지 가지도 못했다는 뜻입니다. 이 실습이 **웹 서버(Live Server 같은) 위에서** 돌려야 하는 이유예요.
- **CSV 줄 끝에 `\r`이 숨어 있다.** `sangpum.csv`를 열어 보니 줄바꿈이 `\r\n`(Windows)이었어요. `split("\n")`으로 나누면 첫 줄이 `"10,핸드크림\r"`이 되어 `parts[1]`이 `"핸드크림\r"`이 됩니다. HTML로 출력하면 보이지 않아서 티가 안 나지만, 그 값을 비교하거나 DB에 넣을 땐 문제가 될 수 있어요. (마지막 줄은 `trim()`이 정리해 줘서 괜찮았습니다.)
- **`if (lines[i] !== "")`** 는 `trim()`을 이미 했기 때문에 사실상 안전장치예요. 데이터 중간에 빈 줄이 있을 때를 대비한 거라고 이해했습니다.

**🐸 느낀 점**: JSON은 `data[i].code`로 이름을 불러 쓸 수 있는데 CSV는 `parts[0]`처럼 **번호를 외워야** 해서 유지보수가 힘들겠다 싶었어요. 그리고 `\r` 같은 눈에 안 보이는 글자가 데이터에 숨어 있을 수 있다는 걸 알게 됐습니다.

---

## 04. 실무적인 Ajax — fetch, async / await, axios

`XMLHttpRequest`는 `readyState`, `status`를 직접 확인해야 해서 코드가 길었어요. 그래서 요즘 쓰는 방식 세 가지를 같은 일(상품 JSON 읽어 출력)로 비교했습니다.

> 📂 **js20ajax_real.html** — 원본 24~44행 (1번: `fetch` + `then`)

```javascript
function funcFetch() {
    fetch("sangpum.json")                       // 요청을 보내고 Promise를 돌려받음
        .then(response => {
            if (!response.ok) {                  // 200번대가 아니면
                throw new Error("서버 오류");
            }
            return response.json();              // 본문을 JSON 객체로 변환 (이것도 Promise)
        })
        .then(data => {                          // 위 return의 결과를 받음
            let output = "<b>fetch then 결과</b><br>";
            data.forEach(item => {
                output += "코드:" + item.code + ", 품명:" + item.sang + "<br>";
            });
            document.getElementById("result").innerHTML = output;
        })
        .catch(error => {                        // 중간에 어디서든 에러가 나면 여기로
            document.getElementById("result").innerHTML = "에러 발생 : " + error;
        });
}
```
> 📍 줄 위치: js20ajax_real.html `funcFetch` 24~44행 / `fetch` 25행 / `response.ok` 27행 / `response.json()` 30행 / 두 번째 `then` 32행 / `catch` 41행

> 📂 **js20ajax_real.html** — 원본 47~64행 (2번: `async` / `await` + `fetch`)

```javascript
async function funcAsync() {                     // await를 쓰려면 함수 앞에 async
    try {
        const response = await fetch("sangpum.json");   // 응답이 올 때까지 기다림
        if (!response.ok) {
            throw new Error("서버 오류");
        }
        const data = await response.json();              // 변환이 끝날 때까지 기다림
        let output = "<b>async fetch 결과</b><br>";
        data.forEach(item => {
            output += "코드:" + item.code + ", 품명:" + item.sang + "<br>";
        });
        document.getElementById("result").innerHTML = output;
    } catch (error) {
        document.getElementById("result").innerHTML = "에러 발생 : " + error;
    }
}
```
> 📍 줄 위치: js20ajax_real.html `funcAsync` 47~64행 / `await fetch` 49행 / `response.ok` 50행 / `await response.json()` 54행 / `catch` 61행

> 📂 **js20ajax_real.html** — 원본 66~83행 (3번: `axios`), CDN 연결은 8행

```html
<script src="https://cdn.jsdelivr.net/npm/axios/dist/axios.min.js"></script>
```
```javascript
async function funcAxios() {
    try {
        const response = await axios.get("sangpum.json");
        const data = response.data();               // ← 원본 71행 (아래 삽질 참고)
        ...
    } catch (error) {
        document.getElementById("result").innerHTML = "에러 발생 : " + error;
    }
}
```
> 📍 줄 위치: js20ajax_real.html `axios` CDN 8행 / `funcAxios` 67행~ / `axios.get` 69행 / `response.data()` 71행

### 🔧 세 방식은 뭐가 다를까?

| 구분 | 1) `fetch` + `then` | 2) `async` / `await` + `fetch` | 3) `axios` |
|---|---|---|---|
| 코드 흐름 | `.then`을 줄줄이 이음 | **위에서 아래로** 읽힘 (동기 코드처럼) | `await axios.get(...)` |
| JSON 변환 | `response.json()`을 직접 호출 | `await response.json()`을 직접 호출 | **자동** (`response.data`에 이미 객체) |
| 실패(404 등) 처리 | `response.ok`를 직접 확인 | `response.ok`를 직접 확인 | **상태 코드가 실패면 자동으로 예외** |
| 에러 잡기 | `.catch()` | `try` / `catch` | `try` / `catch` |
| 따로 필요한 것 | 없음 (브라우저 내장) | 없음 | **라이브러리(CDN) 연결** |

| 용어 | 뜻 |
|---|---|
| `Promise` | "나중에 결과를 줄게"라는 약속 객체. `fetch`는 Promise를 돌려줌 |
| `.then(함수)` | 약속이 지켜지면(성공하면) 실행할 함수 |
| `.catch(함수)` | 약속이 깨지면(에러가 나면) 실행할 함수 |
| `async` | 이 함수 안에서 `await`를 쓸 수 있고, 함수가 Promise를 돌려준다는 표시 |
| `await` | Promise의 결과가 나올 때까지 **기다렸다가** 값을 꺼냄 |
| `try` / `catch` | 에러가 나면 `catch`로 점프 |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`response.data()`는 함수가 아니다.** 71행 `response.data()`로 쓰면 이런 에러가 나요. 실제로 3번 버튼을 눌러 보니 화면에 `에러 발생 : TypeError: response.data is not a function`이 떴습니다. `axios`가 JSON을 이미 객체로 바꿔서 `response.data`에 **값으로** 넣어 두기 때문에, 괄호 없이 `response.data`로 써야 해요. (이 파일의 `js21`에서는 `const data = response.data;`로 제대로 쓰여 있습니다.)
- **`alert(data)`가 `[object Object]`를 보여 준다.** 1번 `fetch then`의 34행 `alert(data)`는 배열을 그대로 문자열로 바꾸는 거라 `[object Object],[object Object]`가 떠요. 확인용으로 넣은 코드라면 `console.log(data)`나 `JSON.stringify(data)`로 바꿔야 내용이 보입니다.
- **출력 제목이 복사의 흔적을 보인다.** 3번 결과 제목이 `axios fetch 결과`로 나오는데 `fetch`는 아니죠. 1번을 복사해서 고친 흔적으로 보였어요.
- **`fetch`는 404도 "성공"으로 돌려준다.** 없는 파일(`nofile.json`)을 `fetch`로 불러 보니 예외 없이 `status`가 404, `response.ok`가 `false`인 응답이 왔어요. 그래서 27행처럼 `response.ok`를 직접 확인하는 코드가 꼭 필요합니다. 같은 요청을 `axios.get`으로 보내면 **예외가 던져져서** 바로 `catch`로 갔어요.

**🐸 느낀 점**: `XMLHttpRequest`에서 `fetch then`으로, 그리고 `async` / `await`로 가니까 코드가 점점 **"위에서 아래로 읽히는 문장"** 에 가까워졌어요. 같은 일을 세 번 다르게 짜 보니 "왜 새로운 방식이 계속 나오는가"가 "읽기 쉬워지려고"라는 걸 느꼈습니다. 그리고 `response.data()` 에러 한 줄 덕분에, 라이브러리가 **내가 직접 하던 일(JSON 변환)을 대신 해 주는 대신 사용법이 다르다**는 것도 알게 됐어요.

---

## 05. 더 실무적으로 — 필터, 정렬, 합계를 table로

js21은 `async fetch`와 `axios` 두 가지로 **상품 데이터를 읽어 table로 만들고 합계까지** 계산해요.

> 📂 **sangpum.py** — 전체 (내용은 JSON)

```json
[
    {"code":"1","sang":"안경","su":1,"dan":45000},
    {"code":"3","sang":"가방","su":3,"dan":200000},
    {"code":"2","sang":"모자","su":5,"dan":30000},
    {"code":"4","sang":"장갑","su":0,"dan":5000}
]
```
> 📍 줄 위치: sangpum.py 1~6행

> 📂 **js21ajax.html** — 원본 15~45행 (공통 출력 함수)

```javascript
// 공통 출력 함수 - fetch로 받든 axios로 받든 같은 table을 만든다
function showSangpums(data, title) {
    let output = `<h3>${title}</h3>`;
    output += `<table border="1">`;
    output += `<tr><th>코드</th><th>품명</th><th>수량</th><th>단가</th><th>금액</th></tr>`;

    let total = 0;
    data.forEach(item => {
        let price = item.su * item.dan;                   // 행별 금액
        total += price;                                    // 총액 누적
        output += `
            <tr>
                <td>${item.code}</td>
                <td>${item.sang}</td>
                <td>${item.su}</td>
                <td>${item.dan.toLocaleString()}</td>      // 45000 → 45,000
                <td>${price.toLocaleString()}</td>
            </tr>`;
    });

    output += `<tr><td colspan="4">총 금액 : </td><td><b>${total.toLocaleString()}원</b></td></tr>`;
    output += `</table>`;
    document.querySelector("#result").innerHTML = output;
}
```
> 📍 줄 위치: js21ajax.html `showSangpums` 15행~ / `total` 20, 24행 / `toLocaleString` 30~31행 / 합계 행 `colspan` 38행 / `innerHTML` 마지막 줄

> 📂 **js21ajax.html** — 원본 48~79행 (async fetch 부분)

```javascript
async function funcAsync() {
    const result = document.querySelector("#result");
    result.innerHTML = "데이터를 불러 오는 중...";           // 기다리는 동안 안내

    try {
        const response = await fetch("sangpum.py");
        if (!response.ok) {
            throw new Error(`HTTP 오류 : ${response.status}`);
        }
        const data = await response.json();                  // JSON 객체화
        if (!Array.isArray(data)) {                           // 배열이 맞는지 확인
            throw new Error(`JSON 데이터가 배열이 아니네요`);
        }

        const stockData = data.filter(item => item.su > 0);   // 재고 있는 상품만
        stockData.sort((a, b) => a.code - b.code);            // 코드 오름차순 정렬
        showSangpums(stockData, "ASYNC FETCH 결과");
    } catch (error) {
        result.innerHTML = "오류 발생 : " + error.message;
    } finally {
        console.log("fetch 작업 종료");                        // 성공·실패와 상관없이 실행
    }
}
```
> 📍 줄 위치: js21ajax.html `funcAsync` 48행 / 안내 문구 51행 / `fetch` 54행 / `isArray` 61행 / `filter` 66행 / `sort` 69행 / 출력 호출 73행 / `finally` 76~78행

> 📂 **js21ajax.html** — 원본 82~113행 (axios 부분)

```javascript
async function funcAxios() {
    try {
        const response = await axios.get("sangpum.py", {
            timeout: 3000          // 3초 안에 응답이 오지 않으면 요청을 실패 처리
        });
        const data = response.data;          // 이미 JSON 객체로 변환되어 있음
        if (!Array.isArray(data)) { ... }
        const stockData = data.filter(item => item.su > 0);
        showSangpums(stockData, "Axios 결과");
    } catch (error) {
        result.innerHTML = "Axios 오류 발생 : " + error.message;
    } finally {
        console.log("fetch 작업 종료");
    }
}
```
> 📍 줄 위치: js21ajax.html `funcAxios` 82행 / `axios.get` 88~94행 / `timeout` 91행 / `response.data` 97행 / `isArray` 98행 / `filter` 103행 / 출력 호출 107행 / `finally` 110~112행

두 방식을 같은 데이터로 실행해서 결과를 비교했어요. `장갑`(수량 0)은 둘 다 걸러졌습니다.

| 버튼 | 화면에 나온 순서 | 합계 |
|---|---|---|
| 1번 `async fetch` | 안경(1) → 모자(2) → 가방(3) | 795,000원 |
| 2번 `axios` | 안경(1) → **가방(3) → 모자(2)** | 795,000원 |

합계는 같은데 **순서가 달랐어요.** 1번에는 `sort`가 있고 2번에는 없기 때문입니다.

### 🔧 처음 보는 코드들의 역할

| 코드 | 역할 |
|---|---|
| `Array.isArray(data)` | 받은 데이터가 **배열인지 확인.** 서버가 에러 객체를 보냈을 때 `forEach`에서 터지는 걸 막음 |
| `data.filter(item => item.su > 0)` | 수량이 0보다 큰 것만 남김 (재고 있는 상품) |
| `sort((a, b) => a.code - b.code)` | 코드(문자열)를 **숫자로 빼서** 비교해 오름차순 정렬 |
| `toLocaleString()` | 숫자에 천 단위 쉼표 (`45000` → `45,000`) |
| `timeout: 3000` | axios 설정. 3초(3000ms) 안에 응답이 없으면 실패 처리 |
| `try` / `catch` / `finally` | 성공이든 실패든 `finally`는 **항상 실행** (여기서는 로그) |
| `error.message` | 예외 객체에서 메시지 글자만 꺼냄 |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **axios 쪽에는 `sort`가 빠졌다.** 위 표처럼 axios 결과는 가방(3), 모자(2) 순서로 나왔어요. 같은 데이터를 두 방식으로 읽는 연습이라면 정렬까지 똑같이 맞춰야 비교가 됩니다.
- **주석과 코드가 어긋난다.** 47행 주석은 `// 1. fetch then`인데 코드는 `async` / `await`예요. 그리고 axios 함수의 `finally`에서도 `"fetch 작업 종료"`가 출력돼서, 복사한 흔적이 보였습니다.
- **`sangpum.py`라는 이름.** 이 파일은 JSON을 담고 있는 정적 파일이에요. 제 환경의 정적 서버가 돌려준 `content-type`을 확인해 보니 `text/x-python`이었는데도 `response.json()`은 문제없이 변환됐어요. 형식이 아니라 **내용이 JSON이면** 읽힌다는 걸 확인했습니다. 다만 WEEK 08의 CGI 서버처럼 `.py`를 실행해 주는 곳에 두면 JSON이 아니라 Python 코드로 취급되니, 실제 서버에서는 `sangpum.json`처럼 내용에 맞는 이름을 쓰는 게 안전할 것 같아요.
- **`sort`의 `a.code - b.code`는 문자열을 뺀다.** `code`가 `"1"`, `"3"`, `"2"`처럼 **문자열**이지만, `-` 연산자가 숫자로 바꿔 주기 때문에 정렬이 됐어요. 그냥 `+`를 썼다면 문자열 연결이 됐을 거라, 연산자마다 형 변환이 다르다는 걸 WEEK 09 `==`와 연결해서 다시 기억했습니다.

**🐸 느낀 점**: `showSangpums` 하나를 공통 함수로 빼 두고 `fetch`와 `axios`가 둘 다 그걸 부르는 구조가 인상적이었어요. "**데이터를 받아 오는 부분**"과 "**화면에 그리는 부분**"을 나누니까, 받는 방법을 바꿔도 화면 코드는 그대로였습니다. SQL의 View처럼 같은 결과를 여러 곳에서 쓰는 느낌이었어요.

---

## 06. 미니 문제 — 로그인 확인 후 고객 목록 출력

배운 걸 모아서, **아이디·비밀번호가 맞으면 고객 목록을 읽어 table로 보여 주는** 페이지를 만들었어요.

> 📂 **gogekdata.json** — 전체 (고객 6명, 한 줄로 이어진 JSON)

```json
[ { "name": "이기자", "tel": "111-1111", "gender": "남" },
  { "name": "김영희", "tel": "222-2222", "gender": "여" },
  { "name": "박철수", "tel": "333-3333", "gender": "남" },
  { "name": "최미영", "tel": "444-4444", "gender": "여" },
  { "name": "강민수", "tel": "555-5555", "gender": "남" },
  { "name": "한소희", "tel": "666-6666", "gender": "여" } ]
```
> 📍 줄 위치: gogekdata.json 1행 (원본은 한 줄. 보기 좋게 줄바꿈해 적음)

> 📂 **js_ajax_quiz.html** — 원본 7~66행에서 골라 줄인 것

```html
<style>
    .man   { color: yellow; }
    .woman { color: blue; }
</style>

<script>
    window.onload = function () {
        document.getElementById("btnShow").onclick = showCustomers;
    };

    async function showCustomers() {
        const id = document.getElementById("userid").value;
        const password = document.getElementById("password").value;
        const result = document.getElementById("result");

        // 1) 로그인 확인 - 틀리면 여기서 끝
        if (id !== "python" || password !== "123") {
            result.innerHTML = "아이디 또는 비밀번호가 틀렸습니다.";
            return;
        }

        try {
            // 2) 고객 데이터 읽기
            const response = await fetch("gogekdata.json", { method: "GET" });
            if (!response.ok) {
                throw new Error("HTTP 오류: " + response.status);
            }
            const customers = await response.json();

            // 3) table 만들기 - 성별에 따라 이름에 다른 class
            let output = `<table><tr><th>고객명</th><th>고객전화</th><th>성별</th></tr>`;
            customers.forEach(function (customer) {
                const colorClass = customer.gender === "남" ? "man" : "woman";
                output += `<tr>
                    <td class="${colorClass}">${customer.name}</td>
                    <td>${customer.tel}</td>
                    <td>${customer.gender}</td>
                </tr>`;
            });
            output += "</table>";
            result.innerHTML = output;
        } catch (error) {
            result.innerHTML = "에러 발생 : " + error;
        }
    }
</script>
```
> 📍 줄 위치: js_ajax_quiz.html `.man`, `.woman` 8~9행 / `window.onload` 13~15행 / `showCustomers` 17행 / 로그인 확인 22~25행 / `fetch` 28행 / `response.ok` 32행 / `response.json()` 36행 / `forEach` 47행 / `colorClass` 48~49행 / `class="${colorClass}"` 53행 / `catch` 63행 / 비밀번호 입력창 72행

| 단계 | 코드 | 역할 |
|---|---|---|
| 1 | `id !== "python" \|\| password !== "123"` | 하나라도 틀리면 안내 문구를 쓰고 **`return`으로 끝냄** |
| 2 | `await fetch("gogekdata.json")` | 로그인에 성공했을 때**만** 데이터를 읽음 |
| 3 | `customer.gender === "남" ? "man" : "woman"` | 성별로 class 이름을 고르는 **삼항 연산자** |
| 4 | `class="${colorClass}"` | CSS class를 JavaScript가 정해서 붙임 |

이 한 파일에 **WEEK 08의 CSS class**, **WEEK 09의 삼항 연산자·`forEach`·이벤트**, **이번 주의 `fetch`·`async`** 가 다 들어 있어서 복습하는 느낌이었어요. 실행해서 `python` / `123`을 넣으면 6명이 table로 나왔고, 비밀번호를 틀리게 넣으면 `아이디 또는 비밀번호가 틀렸습니다.`가 떴습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **남자 이름이 흰 바탕에 노란색이다.** `.man { color: yellow; }`(8행)로 되어 있는데 배경(`body`)을 따로 안 정해서 흰색 바탕에서 **글씨가 거의 안 보여요.** 실제 계산된 색이 `rgb(255, 255, 0)`이었습니다. 어두운 배경을 쓰는 게 아니라면 `blue`나 `navy`처럼 진한 색이어야 해요.
- **`file://`로 열면 "Failed to fetch"가 난다.** 파일을 그냥 더블클릭해서 연 상태에서 `python` / `123`을 넣었더니 `에러 발생 : TypeError: Failed to fetch`가 떴어요. `fetch`도 `XMLHttpRequest`처럼 웹 서버 위에서만 데이터 파일을 읽어요.
- **로그인 확인은 보안이 아니다.** 이 페이지는 화면에 `id: python / pwd: 123`이 써 있고, 코드 22행에도 같은 값이 그대로 있어요. 브라우저로 내려온 JavaScript는 누구나 **소스 보기**로 읽을 수 있어서, 이런 클라이언트 쪽 확인은 연습용일 뿐이고 실제 서비스의 로그인은 **서버에서** 해야 합니다. 이건 WEEK 06 `db3maria.py`에서 DB로 로그인을 확인하던 방식이 서버 쪽이었다는 점과 이어서 이해했어요.
- **`password` 칸은 `type="password"`로 되어 있다.** 72행은 입력한 글자가 가려져요. 반면 WEEK 09의 `test.html`에서는 비밀번호 칸이 `type="text"`였던 게 대비됐습니다.

**🐸 느낀 점**: 이 문제를 풀면서 "**조건이 틀리면 먼저 `return`으로 나가고, 맞을 때만 다음 단계로 간다**"는 구조가 WEEK 09의 입력 검사와 똑같다는 걸 알았어요. 그리고 "로그인 확인"이 `if`문 하나로 끝나는 게 신기하면서도, 그 값이 화면에 그대로 써 있어서 이게 진짜 보안이 아니라는 게 확 와닿았습니다.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| 객체 생성 3가지 방법과 `this`를 설명할 수 있다 | 🟢 |
| 객체 안에 객체·배열·메소드를 넣고 이름으로 꺼낼 수 있다 | 🟢 |
| Ajax가 무엇이고 왜 화면을 새로고침하지 않는지 설명할 수 있다 | 🟢 |
| `XMLHttpRequest`의 `readyState`와 `status`를 읽을 수 있다 | 🟡 |
| `JSON.parse`와 `split`으로 JSON, CSV를 읽을 수 있다 | 🟢 |
| `fetch` + `then`, `async` / `await`, `axios`의 차이를 비교할 수 있다 | 🟡 |
| `Promise`, `async`, `await`를 제 말로 설명할 수 있다 | 🟡 |
| `file://`로 열었을 때 데이터 파일을 못 읽는 이유를 설명할 수 있다 | 🟢 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

AI 모델의 결과를 사람이 보려면, 모델이 만든 값을 **JSON으로 서버에서 받아 화면에 그려 주는** 구조가 필요해요. 이번 주에 `fetch`로 JSON을 받아 table을 그린 흐름(`js21`)이 그 가장 작은 모양이었습니다. 예를 들어 탐지 결과나 센서 상태를 상황판에 올릴 때, 페이지 전체를 새로 만들지 않고 **필요한 데이터만 받아 일부만 갱신**하는 게 Ajax의 쓰임이에요.

또 하나는 **데이터 형식**입니다. 같은 상품 데이터를 JSON과 CSV로 읽어 보니, JSON은 이름으로 꺼내고 CSV는 번호로 꺼내야 하고, 줄 끝에 눈에 안 보이는 `\r`까지 숨어 있었어요. 여러 센서와 시스템의 데이터가 오가는 곳일수록 **형식을 어떻게 정하고 어떻게 검증하느냐**가 기본기라고 느꼈습니다. 마지막으로, 소스에 비밀번호가 그대로 보이던 로그인 문제처럼 **보안이 필요한 판단은 서버에서 해야 한다**는 점도 방산에서는 특히 중요할 것 같아요.

## NEXT

이번 회차(09.5)는 WEEK 09와 짝을 이루는 사이사이 회차였어요. 다음 WEEK에서 이어서 정리해 보겠습니다. 🐸
