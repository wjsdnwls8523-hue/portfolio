> ⚠️ **이 문서의 `📂` `📍` 표시와 아래 메모·파일 색인은 정리용 참고입니다. 네이버 블로그에 올릴 때는 지우세요.**
> - `📂`은 "이 코드가 어느 파일의 것인지", `📍`은 "그 파일의 몇 행인지"를 적은 **개인용 태그**예요. 코드 블록이 원본 그대로인지, 골라서 줄인 건지도 `📂` 줄에 적었습니다.
> - 이번엔 파일을 폴더째 연결하신 게 아니라 **코드를 붙여 넣어 주셨기 때문에**, 폴더 이름은 제가 확인하지 못했어요. 그래서 파일 이름만 적었고, 행 번호도 붙여 넣어 주신 텍스트 기준입니다. 편집기와 1~2행 차이가 나면 위아래를 찾아보세요.
> - 코드 속 **본명**(js9의 직원 목록, js14의 `mouseover` 문구)은 글에서 `피터`로 바꿨어요.
> - 모든 코드는 Chromium으로 직접 실행해서 결과를 확인했습니다. `alert`/`confirm`/`prompt`는 자동으로 확인을 눌렀어요. `bootstrap`과 `axios`는 CDN 주소를 쓰는 코드인데, 제 환경에서는 CDN이 막혀 있어서 글에는 원문 그대로 두고 확인만 같은 라이브러리를 로컬로 불러서 했습니다.
> - **"오늘의 삽질"은 직접 겪은 일이 아니라, 코드를 읽고 실행해 보고 발견한 것**이에요. **"🐸 느낀 점"** 도 코드를 보고 쓴 초안이니, 실제 느낌과 다르면 고쳐 쓰세요.

> 📂 **파일 → 글의 어느 부분 → 한 줄 역할** (나만 보는 색인, 이번 글에 나오는 파일)
>
> | 글의 부분 | 파일 | 한 줄 역할 |
> |---|---|---|
> | 01 | `js1.html` | `<script>` 위치, `document.write` / `console.log` / `textContent` 출력 |
> | 02 | `js2.html` | 변수(`var` / `let` / `const`), 자료형, scope, 연산자 |
> | 03 | `js3if.html` | `if`, `switch` |
> | 03 | `js4for.html` | `for`, 이중 반복, 구구단 table |
> | 03 | `js5while.html` | `while`, `continue`, `break` |
> | 04 | `js6array.html` | 배열 만들기, 반복, 삭제, 구조 분해, 전개 연산자 |
> | 05 | `js7func.html` | 함수 선언, 매개변수, 반환값, 전역 / 지역 변수 |
> | 05 | `js8func.html` | `alert` / `confirm` / `prompt` |
> | 05 | `js9func.html` | arrow function, `filter` / `map` / `forEach` |
> | 06 | `js10event.html` | 이벤트 처리 함수를 연결하는 여러 방법 |
> | 06 | `js11event.html` | `select`로 배경색·글자색 바꾸기 |
> | 06 | `js13event.html` | `onclick`, `addEventListener`, `removeEventListener` |
> | 06 | `js14event.html` | 여러 이벤트 종류, `preventDefault` |
> | 07 | `js12inner.html` | DOM: `innerHTML` vs `innerText` |
> | 08 | `js15errorchk.html` | form 입력 검사 + 정규표현식 |
> | 08 | `test.html` | 로그인 form에서 `submit` 가로채기 |

---

# WEEK 09 — JavaScript 기초: 변수부터 이벤트, DOM, 입력 검사까지

안녕하세요, 개구리연구소장 피터입니다 🐸

지난주에 HTML과 CSS로 화면의 뼈대와 모양을 만들었죠. 그런데 그 화면은 가만히 있기만 했어요. 이번 주는 드디어 **JavaScript**로 화면을 움직여 봤습니다. 변수와 반복문 같은 문법은 Python이랑 닮은 점이 많았는데, 버튼을 누르면 글자가 바뀌고 입력값을 검사해서 alert를 띄우는 순간부터는 완전히 새로운 세계였어요 ㅋㅋㅋ

## 이번 주에 다룬 것들

- `<script>` 위치와 출력 방법: `document.write`, `console.log`, `textContent`
- 변수 선언 `var` / `let` / `const`, 자료형, scope, 연산자
- 조건문 `if` / `switch`, 반복문 `for` / `while`
- 배열: 만들기, 반복(`for` / `for...of` / `for...in`), `delete` vs `splice`, 구조 분해, 전개 연산자
- 함수: 선언, 매개변수, 반환값, 전역 / 지역 변수, 대화상자 함수, arrow function
- 배열 고차 함수: `filter`, `map`, `forEach`
- 이벤트: `onclick`, `window.onload`, `DOMContentLoaded`, `addEventListener`, `preventDefault`
- DOM: `getElementById`, `querySelector`, `innerHTML`, `innerText`
- form 입력 검사와 정규표현식

---

## 01. JavaScript의 첫 줄 — script 안에서 화면에 출력하기

JavaScript는 **브라우저 안에서 돌아가는 언어(Client side script)** 입니다. WEEK 08의 CGI는 Python이 서버에서 실행됐는데, 이건 반대로 **내 브라우저에서 실행**돼요. HTML 안에 `<script>` 태그를 쓰면 그 안이 JavaScript가 됩니다.

> 📂 **js1.html** — 출력 방법 세 가지만 골라서 줄인 것

```html
<script>
    window.document.write("환영합니다. JS세상")   // 브라우저 화면에 출력
    document.write("<h2>브라우저에 문자열 출력</h2>");

    // 개발자용 출력 - 화면에는 안 보이고 개발자 도구 console에 찍힘
    console.log("개발자를 위해 표준 출력 장치로 출력");
</script>

<br>여기는 html<br>
<script>
    let a = 10;
    let b = a + 10;
    document.write("<br>b는", b);
</script>

b의 값은 ? <span id="result"></span>입니다.
<script>
    document.getElementById("result").textContent = b;   // 변수 값을 HTML tag 안에 넣기
</script>
```
> 📍 줄 위치: js1.html `document.write` 11~12행 / `console.log` 14행 / 변수 `let a`, `let b` 27~28행 / `document.write("<br>b는", b)` 29행 / `getElementById` 35행

### 🔧 출력 방법 세 가지는 뭐가 다를까?

| 코드 | 어디에 나오나 | 쓰는 때 |
|---|---|---|
| `document.write("...")` | **페이지 본문**, 그 자리에 바로 | 연습용. HTML tag도 그대로 해석돼서 `<h2>`가 제목이 됨 |
| `console.log(...)` | 브라우저 **개발자 도구 console** (화면에는 안 보임) | 개발하면서 값을 확인할 때 |
| `요소.textContent = 값` | **id로 찾은 tag 안** | 이미 있는 자리에 값을 채울 때 |

여기서 하나 정리해 둘 게 있어요. `<script>`는 **위에서부터 읽히는 순서대로** 실행돼요. 그래서 위쪽 `<script>`에서 만든 변수 `b`를 아래쪽 `<script>`에서 그대로 쓸 수 있었습니다. (script가 여러 개여도 하나의 페이지 안에서는 같은 변수 공간을 쓰는 거예요.)

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`<b>`와 `<i>`를 닫지 않았다.** 19~20행이 `document.write("<b>굵은 문자열 출력<b>")`처럼 끝나요. 닫는 tag는 `</b>`인데 `<b>`를 한 번 더 쓴 거죠. 실제로 열어 보니 그 뒤에 나오는 링크도 **굵고 기울어진 채(`900` / `italic`)** 이어졌어요. 브라우저가 알아서 고쳐 주긴 해도, 닫는 tag를 빼먹으면 스타일이 뒤로 번진다는 걸 눈으로 봤습니다.

**🐸 느낀 점**: Python은 `print`가 콘솔로 나가는데, JavaScript는 "화면에 쓰는 것"과 "개발자에게만 보이는 것"이 따로 있더라고요. 지난주에 `print`가 곧 브라우저 응답이던 CGI와 비교하면서, **같은 출력이라도 어디로 가느냐**를 의식하게 됐어요.

---

## 02. 변수, 자료형, scope, 연산자

> 📂 **js2.html** — 원본 12~70행에서 골라 줄인 것

```javascript
var kor;                   // 전통적인 선언. 함수 단위 scope. 같은 이름 재선언 가능
var kor;                   // 에러 없음

let aa;                    // 모던한 선언(ES6). 블록 단위 scope. 같은 이름 재선언 불가
aa = 100;
let bb = 20.5;
const cc = 300;            // 상수. 값 수정 불가
bb = bb + 10;
let dd = false;
let msg = "변수 선언 이해";

document.write("type 확인:", typeof(1), " ", typeof(true), " ", typeof('안녕'), " ",
               typeof(null), " ", typeof(undefined));

// 참조형: 객체의 주소를 기억
let kbs = {name: "kbs방송"};
let mbc = kbs;             // 주소 복사 - 같은 객체를 가리킴
```
> 📍 줄 위치: js2.html `var` 12~13행 / `let aa` 15행 / `const cc` 19행 / `typeof` 26~28행 / `kbs`, `mbc` 33~34행

| 선언 | scope | 재선언 | 값 변경 |
|---|---|---|---|
| `var` | 함수 단위 | 가능 | 가능 |
| `let` | **블록 `{}` 단위** | 불가 | 가능 |
| `const` | 블록 단위 | 불가 | **불가** (상수) |

`typeof`로 확인한 결과는 이렇게 나왔어요.

| 값 | `typeof` 결과 |
|---|---|
| `1`, `-1.5` (정수·실수 구분 없음) | `number` |
| `true` | `boolean` |
| `'안녕'` | `string` |
| `null` | **`object`** |
| `undefined` | `undefined` |

`null`이 `object`로 나오는 게 신기했어요. 이건 JavaScript에서 아주 오래된 특징이라고 하더라고요.

**scope**는 중괄호 `{ }`가 안쪽 영역을 만들어요. 바깥에서 만든 변수는 안쪽에서 보이지만, 안쪽에서 만든 변수는 바깥에서 보이지 않습니다.

> 📂 **js2.html** — 39~51행

```javascript
let v1 = 1;
let kk = 50;
document.write(v1, " ", kk);
{
    let v2 = 2;
    document.write("<br>", v2, " ", kk);       // 바깥 kk가 보임
    {
        let v3 = 3;
        document.write("<br>", v3, " ", kk);
        document.write("<br>", v1, " ", v2);   // 안쪽에서 바깥 v1, v2 모두 보임
    }
}
document.write("<br>", kk);                    // 안쪽 v2, v3는 여기서 못 씀
```
> 📍 줄 위치: js2.html 39~51행

연산자는 Python과 비슷한 부분(우선순위, `&&`/`||`)과 다른 부분을 같이 확인했어요.

> 📂 **js2.html** — 57~70행에서 골라 줄인 것

```javascript
let x = 5, y = 2;
document.write("산술연산 :", x+y, " ", x/y, " ", x%y);          // 7 2.5 1
document.write("관계연산 :", x>y, " ", x<=y, " ", x==y, " ", x!=y);
document.write("논리연산 :", x>y && x<=y, " ", x>y || x<=y);    // && : and, || : or
document.write("누적연산 :", x, " ", x=x+1, " ", x+=1, " ", ++x);
document.write("삼항연산 :", (x>y) ? 1000 : 3+4);
document.write("a" + "b" + "77" + "만세");                      // 문자열 더하기

let e, n, g;
e = n = g = 6 + 5;                                              // 할당 연산 체이닝
```
> 📍 줄 위치: js2.html `let x=5, y=2` 57행 / 산술 59행 / 관계 60행 / 논리 61행 / 누적 62행 / 삼항 63행 / 문자열 67행 / 체이닝 70행

| 코드 | 실행해서 나온 결과 | 알게 된 것 |
|---|---|---|
| `x/y` | `2.5` | 나눗셈은 정수로 잘리지 않음 |
| `x, x=x+1, x+=1, ++x` | `5 6 7 8` | 인자가 **왼쪽부터 차례로** 계산됨 |
| `(x>y) ? 1000 : 3+4` | `1000` | 삼항 연산자 = `조건 ? 참 : 거짓` |
| `"a"+"b"+"77"+"만세"` | `ab77만세` | `+`는 문자열이면 이어 붙임 |
| `e=n=g=6+5` | `11 11 11` | 오른쪽부터 차례로 대입 |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`<h> *변수 연습* </h>`** (js2.html 9행)은 존재하지 않는 tag예요. `<h1>`~`<h6>`이어야 하는데, 브라우저가 모르는 tag는 그냥 무시하고 글자만 보여 줬어요.
- **40행 주석의 "호이스팅".** `let kk = 50; // 호이스팅 발생 - 전역 변수로 인식됨`이라고 적혀 있는데, `kk`가 안쪽 `{ }` 블록에서도 보이는 건 **호이스팅 때문이 아니라 바깥(최상위)에서 선언했기 때문**이에요. 블록 안에서 바깥 변수를 읽을 수 있는 건 scope 규칙 그 자체라서, 주석을 이렇게 고쳐 이해했습니다.

**🐸 느낀 점**: `let`이 "블록이 곧 울타리"라는 걸 중괄호를 중첩해서 눈으로 확인하니까 `var`를 왜 점점 안 쓰는지 알겠더라고요. 그리고 `typeof(null)`이 `object`인 걸 보고, 언어마다 이런 오래된 습관이 하나씩 있구나 싶었습니다.

---

## 03. 조건문과 반복문

### if, switch

> 📂 **js3if.html** — 원본 13~36행에서 골라 줄인 것 (`switch`의 `case "A"` 내부 중괄호는 원본 그대로)

```javascript
let ave = 85;
if (ave >= 90)
    document.write("점수 :" + ave + "이므로 우수");
else if (ave >= 70)
    document.write("점수 :" + ave + "이므로 보통");
else
    document.write("점수 :" + ave + "이므로 저조");

let result = "B";
switch (result) {
    case "A": {
        document.write("매우 우수");
        document.write("good");
    }                                       // break가 없다!
    case "B": document.write("우수"); break;
    case "C": document.write("보통"); break;
    case "D":
    case "F": document.write("불량"); break;
    default: document.write("기타");
}
```
> 📍 줄 위치: js3if.html `let ave` 13행 / `if` 14~19행 / `switch` 26행 / `case "A"` 27~30행 / `case "B"` 31행 / `case "D"`·`"F"` 33~34행 / `default` 35행

`ave = 85`면 `보통`이, `result = "B"`면 `우수`가 나왔어요. 여기서 헷갈렸던 건 `switch`의 **fall-through**(`break`가 없으면 아래 `case`로 계속 내려감)였습니다. `case "A"` 블록 끝에 `break`가 없어서 `result`가 `"A"`이면 어떻게 되는지 직접 돌려 봤어요.

| `result` | 나오는 글자 | 이유 |
|---|---|---|
| `"B"` | `우수` | `case "B"`에서 `break` |
| `"A"` | `매우 우수good우수` | `case "A"` 실행 후 `break`가 없어 `case "B"`까지 내려감 |
| `"D"` 또는 `"F"` | `불량` | `case "D":`는 문장이 없어서 아래 `case "F"`와 같이 처리됨 |

### for

> 📂 **js4for.html** — 원본 11~66행에서 골라 줄인 것

```javascript
// 1) 기본 for (초기값; 조건; 증가값)
for (let a = 1; a <= 5; a = a + 1) {
    document.write("a 값은" + a + "<br>");
}
let a = 1;                                    // 바깥 a (전역)
for (let a = 1; a <= 5; a = a + 1) { ... }    // for 안의 a는 별개 (지역)
document.write("for 블럭 수행 후 a 값은" + a);   // 바깥 a = 1

// 2) 증가·감소
for (let a = 3; a < 11; a += 2) { ... }       // 3 5 7 9
for (let a = 5; a >= 1; a--)   { ... }        // 5 4 3 2 1

// 3) 누적 합 (누적 변수는 반복 안에서 초기화)
let hap = 0;
for (let su = 1; su <= 10; su++) { hap = hap + su; }

// 4) == 와 ===
document.write(10 == "10");                   // true  - 자동 변환 후 비교
document.write(10 === "10");                  // false - type까지 비교

// 5) 1~100 중 2의 배수이나 5의 배수가 아닌 수의 합
let sum = 0;
for (let i = 1; i <= 100; i++) {
    if (i % 2 === 0 && i % 5 != 0) { sum += i; }
}
```
> 📍 줄 위치: js4for.html 기본 11행 / 바깥 `let a`와 안쪽 `for` 14~15행 / `a+=2` 21행 / `a--` 25행 / 다중 for 28행~ / 누적 합 37행 / `==`·`===` 42~43행 / 배수 합 48행

결과는 `2000`으로 나왔어요. (2의 배수 합 2550에서 10의 배수 합 550을 뺀 값이라 계산도 맞아요.)

`==`와 `===`는 이렇게 달랐습니다.

| 비교 | 결과 | 의미 |
|---|---|---|
| `10 == "10"` | `true` | `"10"`을 숫자로 **자동 변환**해서 비교 |
| `10 === "10"` | `false` | **type까지** 같아야 true. 그래서 이 수업 코드도 `===`를 권장으로 표시 |

마지막으로 **구구단**을 table에 출력했어요.

> 📂 **js4for.html** — 원본 55~69행에서 골라 줄인 것

```javascript
document.write("<table border='1'>");
for (let a = 2; a < 10; a++) {
    document.write("<tr>");
    for (let b = 1; b < 10; b++) {
        document.write(`<td>${a}*${b}=${a*b}&nbsp;&nbsp;</td>`);   // 템플릿 문자열
    }
    document.write("<tr>");       // ← 원본 66행: 닫는 </tr>이어야 하는 자리
}
document.write("</table>");
```
> 📍 줄 위치: js4for.html table 시작 56행 / 바깥 for 57행 / `<tr>` 58행 / 안쪽 for 59행 / 템플릿 문자열 63행 / 66행 `document.write("<tr>")`

백틱(`` ` ``)으로 감싼 **템플릿 문자열** 안에 `${변수}`를 쓰면 값이 그 자리에 들어가요. Python의 f-string과 거의 같다고 생각했습니다.

### while

> 📂 **js5while.html** — 원본 11~18행

```javascript
let k = 0;
while (k < 10) {
    k++;
    if (k === 3 || k === 5) continue;   // 3, 5는 건너뛰고 다음 반복으로
    document.write(k + " ");
    if (k === 9) break;                 // 9에서 반복문 탈출
}
```
> 📍 줄 위치: js5while.html `while` 12행 / `continue` 14행 / `break` 16행

화면에는 `1 2 4 6 7 8 9`가 나왔어요. `continue`는 "이번 차례만 건너뛰기", `break`는 "반복문 전체 끝내기"라는 차이가 이 출력 하나로 정리됐습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **구구단 table의 `<tr>`이 닫히지 않는다.** js4for.html 66행이 `document.write("<tr>")`로 되어 있어요. 닫는 `</tr>`을 쓰려던 자리에 여는 tag를 한 번 더 쓴 거죠. 실제로 DOM을 세어 보니 **`<tr>`이 16개(내용이 있는 줄 8개 + 빈 줄 8개)** 였어요. 화면에서는 구구단 줄 사이에 빈 간격이 생긴 것처럼 보입니다.
- **`==`로 쓴 비교가 섞여 있다.** 48행은 `===` 권장이라고 적어 놓고 같은 줄 뒤쪽은 `i%5!=0`이에요. 동작은 같지만 `!==`로 맞춰 쓰는 편이 일관됩니다.

**🐸 느낀 점**: 문법만 보면 Python과 많이 닮았는데, `{ }`와 `;`, 그리고 `switch`에서 `break`를 빼먹으면 아래로 계속 내려가는 것 같은 **JavaScript만의 함정**이 코드 곳곳에 있었어요. 특히 오타 하나가 에러 없이 이상한 화면을 만드는 걸 구구단에서 직접 봤습니다.

---

## 04. 배열 — 순서가 있는 자료의 묶음

배열(Array)은 순서가 있는 여러 자료를 **하나의 이름과 번호(index)** 로 관리하는 자료구조예요.

> 📂 **js6array.html** — 원본 14~34행에서 골라 줄인 것

```javascript
let aa = new Array();                    // 크기는 가변적
aa[0] = 10; aa[1] = 5.6; aa[3] = "결과는"; aa[4] = '안녕'; aa[5] = true;
aa[6] = {kbs: 9, sbs: 5};                // 값의 type은 자유. 객체도 가능
document.write('배열 크기 :', aa.length);   // 7

let bb = new Array(100, 200, 300);       // 선언하면서 초기값
let cc = [];                             // 배열 리터럴 (권장)
cc[0] = "oscar";
cc.push('seoul');                        // 맨 끝에 추가
cc.push(2026, 9, 18);
cc[99] = 'wow';
document.write(`cc 배열의 크기는 ${cc.length}`);   // 100
```
> 📍 줄 위치: js6array.html `new Array()` 14행 / 요소 대입 15~16행 / 초기값 있는 `bb` 24행 / `cc=[]` 28행 / `push` 30~31행 / `cc[99]` 34행

| 코드 | 결과 | 알게 된 것 |
|---|---|---|
| `aa.length` | `7` | `aa[2]`를 안 넣었어도 **마지막 index + 1** |
| `cc[99] = 'wow'` 후 `cc.length` | `100` | 중간이 비어도 길이는 늘어남 |
| `typeof(aa)` | `object` | 배열도 객체의 한 종류 |

반복해서 꺼내는 방법은 세 가지를 비교했어요.

> 📂 **js6array.html** — 원본 71~85행

```javascript
let korea = ["가을", "미세먼지없음", "쾌청"];

for (let i = 1; i < korea.length; i++) {   // 방법 1: index로 (i를 1부터 시작)
    document.write(korea[i] + " ");
}
for (let i of korea) {                      // 방법 2: 값을 하나씩
    document.write(i + " ");
}
for (let i in korea) {                      // 방법 3: index를 하나씩
    document.write(korea[i] + " ");
}
```
> 📍 줄 위치: js6array.html `korea` 71행 / 방법 1 74행 / 방법 2 78행 / 방법 3 82행

| 방법 | 꺼내 주는 것 | 출력 |
|---|---|---|
| 1) 일반 `for` | index (내가 정함) | `미세먼지없음 쾌청` |
| 2) `for...of` | **값** | `가을 미세먼지없음 쾌청` |
| 3) `for...in` | **index** (그래서 `korea[i]`로 꺼냄) | `가을 미세먼지없음 쾌청` |

배열에서 요소를 지우는 방법은 `delete`와 `splice`의 차이가 컸습니다.

> 📂 **js6array.html** — 원본 86~94행

```javascript
let ar = ['i', 'go', 'home'];
delete ar[1];                  // 'go' 삭제. 자리는 남음. length는 그대로
document.write(ar, " ", ar.length);    // i,,home 3

ar = ['i', 'go', 'home'];
ar.splice(1, 1);               // index 1부터 1개 삭제. 뒤가 앞으로 당겨짐
document.write(ar, " ", ar.length);    // i,home 2
```
> 📍 줄 위치: js6array.html `delete` 88행 / `splice` 93행

마지막으로 **구조 분해 할당**과 **전개 연산자**입니다.

> 📂 **js6array.html** — 원본 97~125행에서 골라 줄인 것

```javascript
// 구조 분해: 배열·객체의 값을 한 번에 여러 변수에
let nums = [1, 2, 3, 4];
let [a1, a2, a3, a4] = nums;
let [b1, , , b4] = nums;                  // 필요 없는 값은 비워서 건너뜀

let saram = {irum: "홍길동", nai: 25};
let {irum, nai} = saram;                   // 객체는 key 이름으로 꺼냄

// 전개 연산자 ...: 펼쳐서 복사·결합
let fruits = ["apple", 'peach', 'melon'];
let imsi = [...fruits];                    // 새 배열로 복사
document.write(fruits === imsi);           // false (다른 배열)
let fr = fruits;                           // 주소 복사
document.write(fruits === fr);             // true  (같은 배열)

const a = ['apple', 'peach'];
const b = ['melon', 'banana'];
const c = [...a, ...b];                    // 배열 합치기
document.write(c.join(" "));               // apple peach melon banana
```
> 📍 줄 위치: js6array.html 구조 분해(배열) 98~101행 / 구조 분해(객체) 105~106행 / 전개 복사 113~115행 / 주소 복사 116~117행 / 합치기 120~125행

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **방법 1의 `i`가 1부터 시작한다.** 74행 `for (let i=1; ...)` 때문에 `"가을"`(index 0)이 빠졌어요. 세 방법을 같은 결과로 비교하려던 거라면 `i=0`부터여야 합니다. 이 결과 차이 덕분에 오히려 "index는 0부터"를 몸으로 기억했어요.
- **같은 반복문이 두 번 있다.** 39~43행의 `dd[m] = m+1` 반복이 45~49행에 거의 똑같이 한 번 더 나와요. 결과는 같지만 복사하다 남은 흔적 같아서, 정리하면서 한 번만 쓰도록 이해했습니다.
- **`delete`는 자리를 남긴다.** `delete ar[1]` 뒤에도 길이가 3 그대로라서, 지운 자리는 빈 칸(`undefined`)이 됐어요. 진짜로 줄이려면 `splice`가 맞습니다.

**🐸 느낀 점**: 배열 안에 숫자, 문자열, true, 객체, **함수까지** 들어갈 수 있다는 게(원본 56~68행의 `myarr`) Python 리스트보다 더 자유로워서 신기했어요. 그리고 `fruits === imsi`가 `false`인 걸 보니, 복사와 주소 치환의 차이가 확실히 보였습니다.

---

## 05. 함수

### 선언과 호출, 매개변수, 전역 / 지역 변수

> 📂 **js7func.html** — 원본 8~39행, 56~92행에서 골라 줄인 것

```javascript
function bb() {
    document.write("bb 함수 실행 성공");
    cc(10);                       // 함수가 다른 함수를 호출 (반환 값은 무시)
    let re = cc(5);               // 반환 값을 받아서 사용
    dd(7, 8);
    dd(7, 8, 9);                  // 매개변수 개수가 달라도 실행됨
    dd(7);
    dd();
}
function cc(para) {
    let kk = para + 10;
    return kk;                    // 호출한 곳으로 값을 돌려줌
}
function dd(para1, para2) {
    document.write(`dd 함수에서 ${para1} ${para2}`);
}

let a = 100;                      // 전역변수
const b = 200;                    // 전역상수
function func() {
    let c = 300;                  // 지역변수
    const d = 400;                // 지역상수
    document.write(`a:${a} b:${b}`);
    document.write(`c:${c} d:${d}`);
}
```
> 📍 줄 위치: js7func.html `bb` 8~22행 / `cc` 23~27행 / `dd` 29~32행 / 전역 `a`, `b` 34~35행 / `func` 36~41행 / 호출부 `bb()` 86행, `func()` 92행

`dd`를 매개변수 개수를 다르게 호출해 보면 이렇게 나와요.

| 호출 | 출력 |
|---|---|
| `dd(7,8)` | `7 8` |
| `dd(7,8,9)` | `7 8` (세 번째 값은 그냥 무시됨) |
| `dd(7)` | `7 undefined` |
| `dd()` | `undefined undefined` |

Python이라면 `TypeError`가 날 호출이 JavaScript에서는 **에러 없이 `undefined`** 가 돼요. 편하지만 조용히 틀릴 수 있어서 조심해야겠다고 생각했습니다.

내장 함수도 몇 개 써 봤어요.

> 📂 **js7func.html** — 원본 56~63행

```javascript
let str = "Java Script Language";
str.charAt(2);        // 'v'  - 2번째 index 글자
str.bold();           // 굵게 만든 HTML 문자열 (오래된 방식)
Math.abs(-7);         // 7
```
> 📍 줄 위치: js7func.html `let str` 57행 / `charAt` 59행 / `bold` 60행 / `Math.abs` 62행

함수가 "참조형 타입"이라는 것도 확인했어요. `typeof(aa)`가 `function`으로 나옵니다. (77행) 이게 뒤에서 나올 **함수를 변수에 담기**와 **함수를 다른 함수에 넘기기**의 출발점이었어요.

### 대화상자 함수

> 📂 **js8func.html** — 원본 11~24행

```javascript
alert('이름은' + irum + "\n전화번호는" + tel);   // 메시지 창 (확인만)
let result = confirm('Keep Going?');            // 확인 / 취소 → true / false
let juso = prompt('사는 곳 입력', '서초동');       // 입력창 → 입력한 문자열 (취소면 null)
```
> 📍 줄 위치: js8func.html `alert` 14행 / `confirm` 19행 / `prompt` 22행

| 함수 | 사용자가 하는 일 | 돌려주는 값 |
|---|---|---|
| `alert()` | 확인 누르기 | 없음 |
| `confirm()` | 확인 / 취소 선택 | `true` / `false` |
| `prompt()` | 글자 입력 후 확인 | 입력한 문자열 |

### arrow function과 배열 고차 함수

ES6부터는 `function` 키워드 없이 `=>`로 함수를 만들 수 있어요.

> 📂 **js9func.html** — 원본 16~66행에서 골라 줄인 것

```javascript
'use strict';                               // 엄격 모드: 선언 안 한 변수 사용 시 에러

function hap0(a, b) { return a + b; }       // 이름 있는 함수
let niceFunc = hap0;                         // 함수를 변수에 담을 수 있음

let hap1 = function(a, b) { return a + b; }  // 이름 없는 함수를 변수에
let hap2 = (a, b) => a + b;                  // arrow function (한 줄이면 return 생략)
let hap3 = (a, b) => { return a + b };       // 중괄호를 쓰면 return 필요
let double1 = n => { return n * 2 };         // 매개변수가 하나면 괄호 생략
let sayHi = () => document.write(`안녕하세요`);  // 매개변수가 없으면 빈 괄호

let calcFunc = (a, b, op) => {
    if (op === "+") return a + b;
    else if (op === "-") return a - b;
    else if (op === "*") return a * b;
    else if (op === "/") return a / b;
    else return 0;
}
```
> 📍 줄 위치: js9func.html `'use strict'` 16행 / `hap0` 22행 / `hap1` 32행 / `hap2` 38행 / `hap3` 42행 / `double1` 46행 / `sayHi` 49행 / `calcFunc` 67~74행

| 형태 | 예 | 포인트 |
|---|---|---|
| 일반 함수 | `function hap0(a,b){...}` | 이름이 있음 |
| 함수 표현식 | `let hap1 = function(a,b){...}` | 이름 없이 변수에 담음 |
| arrow function | `let hap2 = (a,b) => a+b` | `function` 생략, 한 줄이면 `return`도 생략 |

그리고 이번 주에 제일 재밌었던 **배열 고차 함수**입니다. 함수를 인자로 받아서 배열을 처리해요.

> 📂 **js9func.html** — 원본 83~108행 (원본에 오타가 있는 줄은 아래 삽질 참고)

```javascript
const employees = [
    {name: "가나다", pay: 280},
    {name: "김치국", pay: 350},
    {name: "박치기", pay: 400},
    {name: "피터",   pay: 500},          // 원본의 본명은 피터로 바꿈
];

// filter: 조건에 맞는 것만 골라 새 배열
const highpay = employees.filter(emp => emp.pay >= 300);

// map: 각 요소를 원하는 모양으로 바꿔 새 배열
const result = highpay.map(emp => {
    return {
        name: emp.name,
        pay: emp.pay,                    // 원본: emp.pqy (오타)
        newPay: emp.pay * 1.1
    };
});

// forEach: 하나씩 꺼내서 실행
result.forEach(emp => {
    document.write(`${emp.name}: 기존 ${emp.pay}만원 -> 인상${emp.newPay}만원<br>`);
});
```
> 📍 줄 위치: js9func.html `employees` 83~88행 / `filter` 90행 / `map` 96~102행 (오타 `emp.pqy`는 99행) / `forEach` 105~107행

| 함수 | 하는 일 | 새 배열을 만드나 |
|---|---|---|
| `filter(조건)` | 조건이 참인 것만 남김 | 예 (길이가 줄 수 있음) |
| `map(변환)` | 각 요소를 바꿈 | 예 (길이 그대로) |
| `forEach(실행)` | 하나씩 꺼내 실행만 함 | **아니오** (반환 값 없음) |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`emp.pqy` 오타.** 99행 `pay:emp.pqy`는 `emp.pay`여야 해요. 실제로 실행하니 출력이 `김치국: 기존 undefined만원 -> 인상385.00000000000006만원`처럼 나왔습니다. 에러는 안 나고 `undefined`만 조용히 찍혔어요. 그래서 화면에 `undefined`가 보이면 그게 오류의 신호라는 걸 알게 됐어요.
- **`385.00000000000006`.** `350 * 1.1`이 딱 `385`가 아니라 길게 나왔어요. 소수 계산은 오차가 생기니까, 금액을 다루면 `toFixed()`나 정수 계산으로 정리해야겠다고 메모했습니다.
- **`hap1`은 만들어 놓고 안 썼다.** 32~35행에서 `hap1`을 만든 뒤 바로 아래에서 `hap0(3,4)`를 또 호출했어요. 함수 표현식을 써 보려던 거라면 `hap1(3,4)`여야 합니다.
- **`welcom`의 삼항 연산자 (js9func.html 54행).** `let welcom = (age < 30) ? () => document.write(...) : document.write(...)`에서 `age`가 25라서 지금은 괜찮지만, 거짓 쪽은 **함수가 아니라 `document.write(...)`를 바로 실행한 값**이에요. `age`를 35로 바꿔 보니 `welcom is not a function`(`TypeError`)이 났습니다. 거짓 쪽도 `() => document.write(...)`처럼 함수로 만들어야 해요.
- **`<script>` 안의 `'use strict'`.** 이 선언은 그 `<script>`에만 적용돼요. 파일에 `<script type='module'>`을 쓰면 자동으로 엄격 모드라는 주석도 같이 정리해 뒀습니다.

**🐸 느낀 점**: `filter` → `map` → `forEach`를 이어서 쓰니까 "조건으로 거르고, 모양을 바꾸고, 하나씩 출력"하는 흐름이 SQL의 `WHERE`와 `SELECT`랑 닮았다고 느꼈어요. 그리고 `pqy` 오타를 찾으면서, **에러 대신 `undefined`로 조용히 틀리는 언어**라는 걸 확실히 배웠습니다.

---

## 06. 이벤트 — 사용자의 동작에 반응하기

이벤트는 **버튼 클릭, 마우스 이동, 키보드 입력, 값 변경, 페이지 로딩, form 전송** 같은 사용자의 동작이나 브라우저의 상황이에요. 이벤트가 일어났을 때 실행되는 함수를 **이벤트 핸들러(event handler)** 라고 부릅니다. 이벤트 핸들러를 연결하는 방법이 여러 가지라서 비교하며 정리했어요.

### 방법 1. HTML 안에 직접 쓰기

> 📂 **js10event.html** — 원본 8~27행 (`<a>` 링크 부분은 아래 삽질 참고)

```html
<script>
    function func() {
        let datetime = '2026-09-18';
        let arrData = datetime.split("-");                         // ["2026","09","18"]
        console.log(`${arrData[0]}년 ${arrData[1]}월 ${arrData[2]}일`);
    }
</script>

<button onclick="func()">이벤트 처리 함수 호출 3</button>
<input type="button" value="이벤트 처리 함수 호출4" onclick="func()"/>
```
> 📍 줄 위치: js10event.html `func` 8~13행 / `split` 11행 / `<button onclick>` 25행 / `<input onclick>` 27행

`on이벤트종류="핸들러함수()"` 형식이에요. 쓰기는 쉬운데 HTML과 JavaScript가 섞여서, js13event.html 75행 주석에도 "html 내에 js를 기술하는 건 w3c는 비권장"이라고 적혀 있었어요.

### 방법 2. 객체 속성 `.onclick`에 함수를 넣기

> 📂 **js13event.html** — 원본 26~65행에서 골라 줄인 것

```javascript
window.onload = function () {                        // 페이지가 모두 로딩된 뒤 자동 실행
    const exBtn1 = document.getElementById("btn1");   // id로 요소 찾기
    exBtn1.onclick = bt1Func;                          // 뒤에 ()를 안 붙임 - 함수 자체를 연결

    const exBtn2 = document.getElementsByName("myBtn");   // name으로 찾기 - 중복 가능해서 배열처럼 나옴
    exBtn2[0].onclick = function () {
        document.getElementById("show").innerHTML = "클릭2 누름";
    }

    const exbtn4 = document.getElementsByTagName("button")[3];   // tag 이름으로 찾기
    exbtn4.onclick = function () { ... }
}
```
> 📍 줄 위치: js13event.html `window.onload` 26행 / `exBtn1.onclick` 34행 / `getElementsByName` 35행 / `exBtn2[0]` 37행 / `getElementsByTagName` 46행

요소를 찾는 방법은 세 가지를 썼어요.

| 찾는 방법 | 돌려주는 것 | 이번 코드에서 |
|---|---|---|
| `getElementById("btn1")` | 요소 **하나** | `id`는 중복이 안 되니까 |
| `getElementsByName("myBtn")` | 요소 **여러 개**(배열처럼) | `btn2`, `btn3`이 같은 `name`이라 `[0]`, `[1]`로 구분 |
| `getElementsByTagName("button")[3]` | tag 이름으로 여러 개 | 4번째 `<button>`이 `btn4` |

### 방법 3. `addEventListener`로 연결하고, `removeEventListener`로 해제하기

> 📂 **js13event.html** — 원본 52~66행

```javascript
// 이벤트 연결
document.getElementById("btn5").addEventListener("click", abcFunc);

function abcFunc() {
    document.getElementById("show").innerHTML = "클릭5 이벤트 연결 처리";
    // 한 번 실행한 뒤 이벤트를 해제
    document.getElementById("btn5").removeEventListener("click", abcFunc);
}
```
> 📍 줄 위치: js13event.html `addEventListener` 52행 / `abcFunc` 59~64행 / `removeEventListener` 63행

`btn5`는 눌러 보니 정말 **딱 한 번만** 반응했어요. `btn1`을 눌러 글자를 바꾼 뒤 `btn5`를 다시 눌러도 글자가 그대로였거든요.

| 방법 | 코드 모양 | 한 이벤트에 여러 핸들러 | 해제 |
|---|---|---|---|
| 1) HTML 속성 | `onclick="func()"` | 불가 | 어려움 |
| 2) 속성 대입 | `요소.onclick = 함수` | **불가** (나중 것이 덮어씀) | `= null` |
| 3) `addEventListener` | `요소.addEventListener("click", 함수)` | **가능** | `removeEventListener` |

### 페이지 로딩 시점: `window.onload` vs `DOMContentLoaded`

요소를 찾으려면 그 요소가 **이미 만들어진 뒤**여야 해서, 이벤트를 연결하는 코드는 로딩이 끝난 뒤에 실행하도록 감쌌어요.

| 이벤트 | 일어나는 때 | 쓴 파일 |
|---|---|---|
| `window.onload` | HTML과 이미지, css 같은 **모든 리소스가 로딩된 뒤** | js13, js14 |
| `DOMContentLoaded` | **DOM이 만들어진 직후** (이미지는 아직일 수 있음, 더 빠름) | js15, test.html |

### 여러 가지 이벤트 종류

> 📂 **js14event.html** — 원본 9~51행에서 골라 줄인 것

```javascript
window.onload = () => {
    // 배경색 바꾸기: 버튼, span, b tag 모두 클릭 이벤트를 받을 수 있음
    document.getElementById("colorW").onclick = function () {
        document.body.style.backgroundColor = "white";
    }
    document.getElementById("colorR").onclick = function () {
        document.body.style.backgroundColor = "rgb(255,0,0)";
    }

    // 이벤트 종류
    document.querySelector(".hello").onclick = () => {                 // 클릭
        document.querySelector("#show").innerText = "안녕하세요";
    }
    document.querySelector("#calc").ondblclick = () => {               // 더블클릭
        document.querySelector("#show").innerText = `연산 결과는 ${10 + 20}`;
    }
    document.querySelector("#name").onmouseover = () => {              // 마우스 올림
        document.querySelector("#show").innerHTML = "<h2>난 피터</h2>";   // 원본의 본명은 피터로 바꿈
    }

    // a tag의 기본 동작(이동)을 막기
    document.querySelector("#daum").onclick = function (event) {
        event.preventDefault();                                         // 기본 기능 삭제
        document.title = "새로운 제목";
    }

    // select 값이 바뀔 때
    const sdata = document.querySelector("#sel");
    sdata.onchange = function () {
        document.querySelector("#show").innerHTML = sdata.value;
    }
}
```
> 📍 줄 위치: js14event.html `window.onload` 9행 / `colorW` 11행 / `colorG` 14행 / `colorR` 17행 / `.hello` 22행 / `ondblclick` 25행 / `onmouseover` 29행 / `preventDefault` 34행 / `document.title` 36행 / `onchange` 46행 (HTML: `colorG` span 62행, `colorR` b 63행)

| 이벤트 | 일어나는 때 | 결과 확인 |
|---|---|---|
| `onclick` | 한 번 클릭 | `안녕하세요` |
| `ondblclick` | **더블**클릭 | `연산 결과는 30` |
| `onmouseover` | 마우스를 올림 | `난 피터` |
| `onchange` | `select` 값이 바뀜 | 고른 직업이 출력됨 |

`querySelector`는 CSS 선택자를 그대로 쓸 수 있어서 편했어요. `.hello`(class), `#calc`(id)처럼요. 지난주 CSS의 selector가 여기서 다시 쓰이더라고요.

`event.preventDefault()`는 태그가 원래 가진 기능을 **끄는** 코드예요. `<a>`는 클릭하면 이동하는 게 원래 기능인데, 이걸 호출하니까 이동하지 않고 `document.title`만 바뀌었습니다.

### 이벤트 + form 값: `select`로 색 바꾸기

> 📂 **js11event.html** — 원본 8~15행, 28~44행에서 골라 줄인 것

```html
<script>
    function colorFunc() {
        document.body.style.backgroundColor = document.frm.bc.value;   // form 이름.요소 이름.value
        document.body.style.color = document.frm.tc.value;
    }
</script>
<form name="frm">
    <select name="bc"> <option value="black">검정</option> ... </select>
    <select name="tc"> <option value="black" selected>검정</option> ... </select>
    <input type="button" value="변경" onclick="colorFunc()">
</form>
```
> 📍 줄 위치: js11event.html `colorFunc` 8~15행 / `backgroundColor` 12행 / `color` 14행 / `<form name="frm">` 20행 / `select bc` 28행 / `select tc` 39행 / 버튼 49행

`document.frm.bc.value`는 `<form name="frm">` 안의 `<select name="bc">`가 가진 값이에요. WEEK 08에서 `name`이 서버가 값을 꺼내는 key라고 했는데, 여기서는 **JavaScript가 값을 꺼내는 길**로도 쓰이는 거예요. 같은 `name`이 서버에서도, 브라우저에서도 쓰인다는 게 재밌었습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`javascript:func` 링크는 아무것도 안 한다.** js10event.html 20행의 `<a href="javascript:func">`은 함수를 **호출하지 않고** 이름만 적었어요. 눌러 봐도 console에 아무것도 안 찍혔습니다. 호출하려면 `javascript:func()`처럼 괄호가 있어야 해요.
- **`javascript:onclick=func` 링크는 더 엉뚱한 일을 한다.** 23행은 "함수를 호출"하는 게 아니라 **`window.onclick`에 `func`를 대입**하는 코드예요. 이 링크를 한 번 누른 뒤부터는 **페이지 어디를 클릭해도** `func`가 실행됐어요. 실제로 제목(`<h3>`)을 클릭했더니 console에 날짜가 찍혔습니다.
- **`btn5`는 한 번만 반응한다.** `removeEventListener`가 의도라면 괜찮지만, 반복해서 눌러야 하는 버튼이라면 63행의 해제 코드를 지워야 해요.
- **주석에 오타가 몇 개 있다.** js11event.html 11행의 `"yello"`(yellow)와 `bgcolor`는 주석 처리돼 있어서 영향이 없고, 이 방식 대신 12행의 `style.backgroundColor`를 쓴 것이 맞는 방식이에요.

**🐸 느낀 점**: 이벤트 연결 방법이 세 가지나 되는 게 처음엔 헷갈렸는데, "하나의 이벤트에 핸들러를 여러 개 달 수 있느냐"로 나눠 보니 기준이 생겼어요. 그리고 `javascript:onclick=func`가 에러 없이 이상한 동작을 만드는 걸 보고, 코드가 **돌아가는 것과 의도대로 돌아가는 것은 다르다**는 걸 다시 느꼈습니다.

---

## 07. DOM — 실행 중에 화면을 바꾸기

DOM은 브라우저가 HTML을 읽어서 만든 **tag들의 구조(객체 트리)** 예요. JavaScript는 이 DOM을 읽고 바꿔서, 페이지를 다시 불러오지 않고도 화면을 바꿀 수 있습니다. 그중에서 요소의 안쪽을 다루는 두 가지를 비교했어요.

> 📂 **js12inner.html** — 원본 8~34행, 43~48행에서 골라 줄인 것

```html
<script>
    function func1() {
        // innerText: tag를 빼고 순수 글자만
        let str1 = document.querySelector("#test1").innerText;
        document.querySelector("#show1").innerHTML = str1;

        // innerHTML: tag까지 포함해서 넣기 - input 두 개가 새로 생김
        let tag1 = "이름 :<input type='text' name='irum'>";
        let tag2 = "나이 :<input type='text' name='nai'>";
        document.querySelector("#test1").innerHTML = tag1 + "<br>" + tag2;
    }
    function func2() {
        let str2 = document.querySelector("#test2").innerHTML;
        document.querySelector("#show2").innerHTML = str2;   // HTML로 해석해서 넣음
        document.querySelector("#show3").innerText = str2;   // 글자 그대로 넣음
    }
</script>

<div id="test1"><h2>innerHTML 연습</h2></div>
<div id="test2"><h1>안녕하세요</h1></div>
<button onclick="func1()">처리1</button>
<button onclick="func2()">처리2</button>
<div id="show1">출력1</div> <div id="show2">출력2</div> <div id="show3">출력3</div>
```
> 📍 줄 위치: js12inner.html `func1` 8~25행 / `innerText` 읽기 16행 / `show1`에 넣기 19행 / `tag1`, `tag2` 21~22행 / `func2` 27~33행 / `show2`, `show3` 31~32행 / 두 `div` 43~44행 / 버튼 45~46행

버튼을 눌러서 나온 결과를 비교하면 차이가 한눈에 보여요.

| 동작 | 화면에 나온 것 |
|---|---|
| `#test1`의 `innerText` 읽기 → `#show1`에 넣기 | `innerHTML 연습` (tag 없는 순수 글자) |
| `#test1`에 `innerHTML`로 tag 문자열 넣기 | **입력창 두 개**(이름, 나이)가 생김 |
| `#test2`의 `innerHTML`을 `#show2`의 `innerHTML`에 | **큰 제목** `안녕하세요` |
| 같은 문자열을 `#show3`의 `innerText`에 | `<h1>안녕하세요</h1>` **그대로 글자로** 보임 |

| 속성 | 읽을 때 | 넣을 때 |
|---|---|---|
| `innerText` | tag를 뺀 **글자만** | 받은 문자열을 **글자 그대로** 표시 |
| `innerHTML` | tag를 **포함한** HTML | 받은 문자열을 **HTML로 해석**해서 표시 |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **주석 속 `getElementsByID`.** js12inner.html 13행의 주석 처리된 줄은 `getElementsByID("test1")`로 되어 있는데, 이 이름의 함수는 없어요. 정확한 이름은 **`getElementById`** (Elements가 아니라 Element, `Id`는 d만 소문자)입니다. 주석이라 실행되진 않지만 그대로 풀어서 쓰면 `TypeError`가 날 코드였어요.
- **`innerHTML`로 넣는 문자열은 HTML로 읽힌다.** 지금 예제는 내가 쓴 문자열이라 괜찮지만, 나중에 **사용자가 입력한 글자**를 `innerHTML`에 그대로 넣으면 그 안의 `<script>`나 tag가 해석될 수 있어요. 사용자 입력은 `innerText`나 `textContent`로 넣는 습관을 들이기로 했습니다.

**🐸 느낀 점**: `innerText`와 `innerHTML`의 차이를 `<h1>` 하나를 두 방식으로 넣어 비교하니까 바로 이해됐어요. WEEK 08에서 CGI가 HTML을 문자열로 `print`하던 것과, 지금 JavaScript가 HTML 문자열을 `innerHTML`로 밀어 넣는 것이 **같은 아이디어**라는 걸 깨달았습니다. 서버가 하느냐 브라우저가 하느냐만 달랐어요.

---

## 08. 입력 검사 — form 값을 보내기 전에 확인하기

form으로 서버에 보내기 전에, **JavaScript가 먼저 값이 올바른지 검사**하는 것까지 해 봤어요. 틀린 값을 서버로 보내기 전에 걸러 주는 거죠.

### 이름, 아이디, 이메일, 나이 검사

> 📂 **js15errorchk.html** — 원본 17~67행에서 골라 줄인 것

```javascript
document.addEventListener("DOMContentLoaded", () => {
    document.querySelector("#btnSend").onclick = chkDataFunc;
    document.querySelector("#btnClear").onclick = clskFunc;
});

function chkDataFunc(event) {
    event.preventDefault();                   // submit 버튼의 기본 동작(전송)을 막기

    // 이름: 비어 있거나 숫자만이면 안 됨
    if (frm.name.value === "" || isNaN(frm.name.value) === false) {
        frm.name.focus();                     // 커서를 그 칸으로 이동
        alert("이름을 입력하세요. 문자만 허용 ");
        return;                               // 함수 탈출 - 아래 검사는 안 함
    }
    // 아이디: 3글자 이상
    if (frm.id.value.length < 3) {
        frm.name.focus();
        alert("id는 3글자 이상 입력하세요");
        return;
    }
    // 이메일: 정규표현식
    let email_regex = /[0-9a-zA-Z][0-9a-zA-Z-]*@[0-9a-zA-Z-]+(\.[_0-9a-zA-Z-]+){1,2}$/;
    if (!frm.email.value.match(email_regex)) {
        frm.email.focus();
        alert("email 형식에 맞게 입력하세요");
        return;
    }
    // 나이: 숫자 1~2자리
    let age_regex = /[0-9]{1,2}$/;
    if (!frm.age.value.match(age_regex)) {
        frm.age.focus();
        alert("나이는 숫자만 입력해라");
        return;
    }
    alert("성공 ! ")
    frm.action = "my.py";                      // 모두 통과하면 서버로 전송
    frm.method = "get";
    frm.submit();
}
```
> 📍 줄 위치: js15errorchk.html `DOMContentLoaded` 17~20행 / `chkDataFunc` 21행 / `preventDefault` 23행 / 이름 검사 26~31행 / 아이디 검사 32~36행 / 이메일 `email_regex` 50행, 검사 51~55행 / 나이 `age_regex` 57행, 검사 58~62행 / 전송 64~66행 / `form` 78행~ (입력창 82, 86, 90, 94행)

여기서 이 코드가 짜임새 있다고 느낀 건 **검사 → 실패하면 `alert` + `focus` + `return`** 이 반복되는 구조예요. 하나라도 실패하면 바로 함수를 빠져나가고, 전부 통과해야만 맨 아래의 `frm.submit()`이 실행됩니다.

| 코드 | 역할 |
|---|---|
| `event.preventDefault()` | `submit` 버튼이 원래 하는 **전송을 막아 두기**. 검사를 통과한 뒤에 코드로 직접 보냄 |
| `isNaN("abc")` | 숫자가 **아니면** `true`. `isNaN(frm.name.value) === false`는 "숫자로 읽힌다"는 뜻이라 이름으로는 거절 |
| `frm.name.focus()` | 틀린 칸으로 커서를 돌려줌 |
| `return` | 함수를 **바로 종료**. 아래 검사는 실행 안 함 |
| `frm.action`, `frm.method` | 코드에서 form의 **보낼 주소와 방식**을 지정 |
| `frm.submit()` | form을 서버로 **직접 전송** |

여기서 `frm.action = "my.py"`, `frm.method = "get"`이 눈에 띄었어요. WEEK 08에서 만든 `my.py`(GET으로 `QUERY_STRING`을 읽던 CGI)와 이름이 같죠. 브라우저에서 보낸 주소를 확인해 보니 `my.py?name=...&id=abc&email=abs%40abc.com&age=123`처럼 **한글은 `%EC%8B...` 같은 코드로, `@`는 `%40`으로** 바뀌어 있었습니다. 주소에 쓸 수 없는 글자는 이렇게 인코딩돼서 간다는 걸 눈으로 봤어요.

### 정규표현식

> 📂 **js15errorchk.html** — 원본 38~48행

```javascript
let re_str = "123Abc가나다45김 asdf1 24길동"
re_str.match(/[1]/);          // 첫 번째 '1'만
re_str.match(/[1]/g);         // g(global): 전부
re_str.match(/[0-9]/g);       // 숫자 한 글자씩 전부
re_str.match(/\d/g);          // 위와 같음
re_str.match(/[0-9 ]+/g);     // 숫자와 공백이 연속된 덩어리
re_str.match(/[가나]/g);      // '가' 또는 '나'
re_str.match(/[가-힣]/g);     // 한글 한 글자씩 전부
re_str.match(/\d{2}/g);       // 숫자 정확히 2개씩
re_str.match(/\d{2,3}/g);     // 숫자 2~3개씩
```
> 📍 줄 위치: js15errorchk.html `re_str` 38행 / 정규식 39~48행

실제로 console에 찍힌 결과를 표로 정리했어요.

| 정규식 | 의미 | 결과 |
|---|---|---|
| `/[1]/g` | `1`이 나오는 곳 전부 | `1`, `1` |
| `/[0-9]/g`, `/\d/g` | 숫자 한 글자씩 | `1 2 3 4 5 1 2 4` |
| `/[0-9 ]+/g` | 숫자·공백이 연속된 덩어리 | `123`, `45`, ` `, `1 24` |
| `/[가나]/g` | `가`, `나` | `가`, `나` |
| `/[가-힣]/g` | 한글 한 글자씩 | `가 나 다 김 길 동` |
| `/\d{2}/g` | 숫자 2개씩 끊어서 | `12`, `45`, `24` |
| `/\d{2,3}/g` | 숫자 2~3개 | `123`, `45`, `24` |

### 로그인 form: `submit` 이벤트를 가로채기

> 📂 **test.html** — 원본 9~34행

```html
아이디 : <input type="text" id="userid" name="userid"><br>
비밀번호 : <input type="text" id="passwd" name="passwd"><br>
<form action="aa.html" name="frm" method="get">
    <input type="submit" value="로그인">
</form>

<script>
    document.addEventListener("DOMContentLoaded", () => {
        // form에 submit 이벤트가 일어나면 formCheck를 실행
        document.querySelector("form[name='frm']").addEventListener("submit", formCheck);
    });

    function formCheck(event) {
        event.preventDefault();        // 서버 전송을 막고 여기서 직접 판단

        const userid = document.getElementById("userid").value;
        const passwd = document.getElementById("passwd").value;

        if (userid === "tom" && passwd === "111") {
            alert("로그인 성공")
        } else {
            alert("로그인 실패")
        }
    }
</script>
```
> 📍 줄 위치: test.html 입력창 9~10행 / `form` 11~13행 / `DOMContentLoaded` 16~18행 / `submit` 연결 17행 / `formCheck` 21~34행 / `preventDefault` 22행 / 값 읽기 24~25행 / 비교 29행

js15는 `submit` **버튼의 click**을 가로챈 거였고, 이 파일은 **form의 `submit` 이벤트**를 가로챈 거예요. 같은 "전송 막기"여도 어느 이벤트에 거는지가 달랐습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **나이 검사가 `abc12`를 통과시킨다.** 57행 `/[0-9]{1,2}$/`는 "끝이 숫자 1~2자리"만 보지, **앞쪽은 보지 않아요.** 실제로 `age`에 `abc12`를 넣었더니 `성공 !`이 떴고, `123`도 통과했습니다 (끝의 `23`이 맞으니까요). `12a`는 끝이 숫자가 아니라 걸러졌어요. 숫자 1~2자리만 받으려면 앞에 `^`를 붙인 `/^[0-9]{1,2}$/`여야 합니다.
- **아이디 검사에서 커서가 엉뚱한 칸으로 간다.** 33행이 `frm.name.focus()`예요. 아이디 칸이 틀렸는데 **이름 칸으로** 커서가 돌아갑니다. 실제로 확인하니 `document.activeElement.id`가 `name`이었어요. `frm.id.focus()`여야 합니다.
- **`value` 속성이 두 번 쓰였다.** 86행 `<input ... value="kor" ... value="good">`에서 같은 속성을 두 번 적었는데, 브라우저는 **앞의 것(`kor`)만** 썼어요. `good`은 무시됐습니다.
- **비밀번호 칸이 `type="text"`다.** test.html 10행의 `passwd` 입력창은 `type="password"`가 아니라 `text`라서 입력한 비밀번호가 **그대로 화면에 보여요.** 그리고 두 입력창은 `<form>` 밖에 있어서(form 안의 `type=text` 개수를 세어 보니 0개), 값이 `action`으로 가는 게 아니라 `getElementById`로 직접 읽어 오는 거였습니다.
- **`my.py`의 주소.** js15의 `frm.action = "my.py"`는 **현재 HTML과 같은 폴더의 `my.py`** 라는 뜻이에요. WEEK 08에서는 `my.py`가 `cgi-bin` 폴더 안에 있었으니, 이 HTML을 `cgi-bin` 밖에서 열면 주소가 `cgi-bin/my.py`여야 맞아요. 지금은 실습으로 form 검사까지만 확인한 거라고 이해했습니다.
- **`reset` 버튼도 이벤트가 걸려 있다.** `자료 삭제` 버튼(`type="reset"`)에 `clskFunc`가 연결돼서 누르면 `alert("b")`가 떠요 (68~70행). 확인용 임시 코드로 보였습니다.

**🐸 느낀 점**: `^`를 안 붙인 정규식이 `abc12`를 통과시키는 걸 직접 넣어 보고 알았어요. "검사 코드가 있다"와 "검사가 제대로 된다"는 다르다는 걸 배웠고, 특히 **테스트 값을 일부러 이상하게 넣어 보는 습관**이 필요하다고 느꼈습니다.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| `var` / `let` / `const`의 scope 차이를 설명할 수 있다 | 🟢 |
| `if` / `switch` / `for` / `while`로 흐름을 짤 수 있다 (fall-through 포함) | 🟢 |
| 배열을 만들고 `delete`와 `splice`의 차이를 설명할 수 있다 | 🟢 |
| 함수와 arrow function을 구분해서 쓸 수 있다 | 🟢 |
| `filter` / `map` / `forEach`를 목적에 맞게 고를 수 있다 | 🟡 |
| 이벤트 핸들러를 연결하는 세 가지 방법을 비교할 수 있다 | 🟢 |
| `innerHTML`과 `innerText`의 차이를 설명할 수 있다 | 🟢 |
| 정규표현식으로 form 입력을 검사할 수 있다 | 🟡 |
| 검사 코드가 틀렸을 때(`^` 누락 같은) 직접 찾아 고칠 수 있다 | 🟡 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

방산 AI 시스템도 결국 **사람이 화면에서 결과를 보고 판단하는 순간**이 있어요. 모델이 탐지한 결과, 센서 상태, 정비 이력 같은 것을 웹 화면에 보여 줄 때, 서버가 매번 페이지를 새로 만들지 않고 **브라우저에서 값만 바꿔 주는** JavaScript가 필요합니다. 이번 주에 배운 `getElementById`와 `innerHTML`, 이벤트로 화면을 갱신하는 흐름이 그 가장 작은 모양이었어요.

또 하나는 **입력 검사**예요. 이번에 `abc12`가 나이 검사를 통과한 것처럼, 검사 규칙이 느슨하면 이상한 값이 시스템 안쪽까지 들어갈 수 있어요. 방산처럼 정확성과 보안이 중요한 곳에서는 입력값을 어디서 어떻게 검증하느냐가 기본기라고 생각합니다. 다만 브라우저의 JavaScript 검사는 사용자가 마음대로 건너뛸 수 있어서, **서버에서도 다시 검사해야 한다**는 점도 같이 기억해 두려고 해요.

## NEXT

지금까지 만든 화면은 값이 전부 코드 안에 들어 있거나, 한 번 입력받고 끝나는 구조였어요. 다음에는 **서버나 파일의 데이터를 화면을 새로 고치지 않고 받아 오는** 쪽으로 넘어갑니다. 🐸
