<h1>1. 안정성을 위한 기술</h1>
<ul>
  <li>
    안정성을 수치로 표현하는 <strong>가용성</strong>, 안정성을 높이기 위한 방법으로 물리적 장비나 프로그램 등을 여러 개 두는 기술인 <strong>이중화</strong>와 <strong>다중화</strong>, 트래픽을 고르게 분산하는 기술인 <strong>로드 밸런싱</strong>에 대해 배운다.
  </li>
</ul>

<br>

<h2>1-1. 가용성</h2>
<ul>
  <li>
    안정성은 특정 기능을 <strong>언제든 균일</strong>한 성능으로 수행할 수 있는 특성으로 정의할 수 있다.
  </li>
  <li>
    안정성의 정도를 나타내는 용어로 <strong>가용성(availability)</strong>과 <strong>고가용성(High Availability)</strong>라는 용어가 있다.
  </li>
    <ul>
      <li>
        가용성이란 컴퓨터 시스템이 특정 기능을 <strong>실제로 수행할 수 있는 시간의 비율</strong>을 의미한다.
      </li>
      <li>
        식으로 정리하면 가용성이란 <strong>'업타입 / (업타임 + 다운타임)'</strong>으로 나타낼 수 있다.
      </li>
        <ul>
          <li>
            업타임(uptime)은 정상적인 사용 시간을, 다운타임(downtime)은 정상적인 사용이 불가능한 시간을 나타낸다.
          </li>
        </ul>
      <li>
        가용성이 큰 경우 전체 사용 시간 중에서 대부분을 사용할 수 있음을 의미하며 이를 고가용성이라 한다. High Availability 혹은 HA라고도 한다.
      </li>
      <li>
        안정적이라고 평가받는 시스템은 <strong>99.999% 이상</strong>을 목표로하며 9가 다섯 개라는 의미에서 파이브 나인스라고도 한다.
      </li>
    </ul>
  <li>
    가용성을 높이기 위해서는 다운타임을 낮추어야하며 여기에는 다양한 방법이 있다.
  </li>
    <ul>
      <li>
        핵심은 문제가 발생하지 않도록 하는 것이 아니라 <strong>문제가 발생하더라도 계속 기능</strong>할 수 있도록 설계하는 것이며 이를 <strong>결함 감내(fault tolerance)</strong>라 한다.
      </li>
    </ul>
</ul>

<br>

<h2>1-2. 이중화</h2>
<ul>
  <li>
    <strong>이중화</strong>는 가용성을 높이기 위한 가장 기본적이고 대표적인 방법으로 쉽게 말해 <strong>백업</strong>을 마련하는 방법을 의미한다.
  </li>
    <ul>
      <li>
        이중화할 수 있는 대상은 서버 컴퓨터, 네트워크 인터페이스(NIC), 스위치 등 물리적 장비뿐만 아니라, 데이터베이스, 웹 서버 프로그램 등 다양하다.
      </li>
      <li>
        이중화의 대상들은 대부분 문제가 발생할 경우 <strong>시스템 전체가 중단</strong>될 수 있는 대상이라는 공통점이 있다.
      </li>
    </ul>
  <li>
    문제가 발생할 경우 <strong>시스템 전체가 중단</strong>될 수 있는 대상을 <strong>단일 장애점(SPoF; Single Point Of Failure)</strong>이라 한다.
  </li>
  <li>
    이중화 구성에는 크게 <strong>액티브/스탠바이(active-standby)</strong>와 <strong>액티브/액티브(active-active)</strong> 두 가지가 있다.
  </li>
    <ul>
      <li>
        <strong>액티브</strong>는 <strong>가동 상태</strong>를 의미하고, <strong>스탠바이</strong>는 <strong>액티브의 백업</strong>으로서 대기하는 상태를 의미한다.
      </li>
      <li>
        <strong>액티브/스탠바이</strong>는 스탠바이 시스템이 있어 <strong>안전한 구성</strong>이지만, 하나의 장비를 사용하기 때문에 <strong>성능상 큰 변화를 기대하기 어렵다</strong>.
      </li>
      <li>
        <strong>액티브/액티브</strong>는 두 시스템 모두를 가동 상태로 두어 <strong>부하를 분산</strong>시킬 수 있다는 장점이 있지만, 한 시스템에 문제가 생기면 다른 시스템에 <strong>부하가 집중되어 문제</strong>가 발생할 수 있다.
      </li>
    </ul>
  <li>
    이중화에서 더욱 확장하여 <strong>여러 개</strong>를 두는 기술도 있으며 이를 <strong>다중화</strong>라고 한다.
  </li>
  <li>
    이중화/다중화의 사례로 <strong>티밍(teaming)</strong>과 <strong>본딩(bonding)</strong>이 있다. 티밍은 주로 <strong>윈도우</strong>에서, 본딩은 주로 <strong>리눅스</strong>에서 사용되는 용어이다.
  </li>
    <ul>
      <li>
        이 기술들은 여러 개의 <strong>네트워크 인터페이스(NIC)</strong>를 이중화/다중화하여 마치 더 뛰어나고 안정적인 성능을 보유한 하나의 인터페이스처럼 보이게 하는 기술이다.
      </li>
      <li>
        예를 들어 <strong>1Gbps</strong> 속도를 지원하는 인터페이스 <strong>세 개를 티밍</strong>을 하면 마치 하나의 <strong>3Gbps 인터페이스</strong>를 사용하는 것과 같은 효과를 얻을 수 있다.
      </li>
    </ul>
</ul>

<br>

<h2>1-3. 로드 밸런싱</h2>
<ul>
  <li>
    서버를 다중화하여도 해결해야하는 문제가 있는데 바로 <strong>트래픽(traffic)</strong>이다. 트래픽은 <strong>주어진 시점에 특정 노드를 경유한 패킷(데이터)의 양</strong>이라 이해하면 쉽다.
  </li>
    <ul>
      <li>
        트래픽이 몰리면 CPU에 높은 부하가 걸리거나 메모리 공간이 트래픽 내용을 저장하기 부족해 질 수 있는 문제가 발생한다.
      </li>
    </ul>
  <li>
    트래픽의 고른 분배를 위해 사용되는 기술이 <strong>로드 밸런싱(load balancing)</strong>이며 이를 수행하는 주체는 <strong>로드 밸런서(load balancer)</strong>이다.
  </li>
    <ul>
      <li>
        로드 밸런서는 L4 스위치와 L7 스위치 등의 네트워크 장비로도 수행이 가능하지만, HAProxy, Envoy, Nginx 등의 소프트웨어로도 로드 밸런싱이 가능하다.
      </li>
        <ul>
          <li>
            <strong>L4 스위치</strong>는 주로 <strong>IP 주소</strong>와 <strong>포트 번호</strong>와 같은 <strong>전송 계층까지의 정보</strong>를 바탕으로 로드 밸런싱을 수행한다.
          </li>
          <li>
            <strong>L7 스위치</strong>는 <strong>URI, HTTP 메시지 일부, 쿠키</strong> 등 <strong>응용 계층</strong>의 정보까지 활용하여 로드 밸런싱을 수행한다.
          </li>
        </ul>
    </ul>
  <li>
    로드 밸런서는 일반적으로 이중화나 다중화된 <strong>서버와 클라이언트 사이</strong>에 위치한다.
  </li>
  <li>
    로드 밸런서가 부하가 균등하게 분산되도록 부하 대상을 선택하는 방법을 <strong>로드 밸런싱 알고리즘</strong>이라 한다.
  </li>
    <ul>
      <li>
        <strong>라운드 로빈 알고리즘(round robin algorithm)</strong>은 단순히 서버를 돌아가며 부하를 전달한다.
      </li>
      <li>
        <strong>최소 연결 알고리즘(least connection algorithm)</strong>은 연결이 적은 서버부터 우선적으로 부하를 전달한다.
      </li>
      <li>
        때로는 단순히 무작위로 고르기도 하며, 해시(hash) 자료 구조를 이용하거나, 가장 짧은 서버를 선택하기도 한다.
      </li>
    </ul>
  <li>
    라운드 로빈 알고리즘이나 최소 연결 알고리즘에는 서버마다 <strong>가중치</strong>를 부여할 수도 있으며 이를 <strong>가중치 라운드 로빈 알고리즘(weighted round robin algorithm)</strong>과 <strong>가중치 최소 연결 알고리즘(weighted least connection algorithm)</strong>이라 한다.
  </li>
</ul>

<h4>서버의 상태를 검사하는 헬스 체크</h4>
<ul>
  <li>
    다중화된 서버 환경에서는 특정 서버가 문제가 생기면 이를 빠르게 감지할 수 있어야하기 때문에 <strong>헬스 체크(health check)</strong>를 이용한다.
  </li>
    <ul>
      <li>
        헬스 체크는 주시적으로 서버가 <strong>현재 요청에 올바른 응답</strong>을 할 수 있는지 검사하는 것이며 주로 <strong>로드 밸러서</strong>에 의해 HTTP, ICMP 등 <strong>다양한 프로토콜들</strong>로 이루어진다.
      </li>
    </ul>
  <li>
    로드 밸런서의 헬스 체크 외에도 서버 간에 <strong>하트비트(heartbeat)</strong>라는 <strong>메시지</strong>를 주기적으로 주고받는 방법도 존재한다. 이는 하트 비트를 주고 받다가 신호가 끊기면 문제 발생을 감지하는 방법이다.
  </li>
</ul>

<h4>포워드 프록시와 리버스 프록시</h4>
<ul>
  <li>
    네트워크에서 서버와 클라이언트는 나란히 붙어 있지 않고 여러 <strong>중간 서버들을 경유</strong>한다. 이때 <strong>실제 자원을 생성하고 클라이언트에게 권한 있는 응답</strong>을 보낼 수 있는 HTTP 서버들을 <strong>오리진 서버(origin server)</strong>라고 한다.
  </li>
    <ul>
      <li>
        클라이언트와 오리진 서버 사이에는 많은 중간 서버가 존재할 수 있다.
      </li>
    </ul>
  <li>
    대표적인 HTTP 중간 서버의 유형으로 <strong>프록시</strong>와 <strong>게이트웨이</strong>가 있다. 프록시는 <strong>포워드 프록시</strong>로, 게이트웨이는 <strong>리버스 프록시</strong>라고도 부른다.
  </li>
    <ul>
      <li>
        <strong>프록시(proxy)</strong>는 클라이언트가 선택한 <strong>메시지 전달 대리자</strong>이다.
      </li>
      <li>
        어떤 프록시를 언제 어떻게 사용할지는 클라이언트가 선택하며 따라서 일반적으로 프록시는 오리진 서버보다 <strong>클라이언트에 더 가깝게 위치</strong>한다.
      </li>
      <li>
        프록시는 주로 <strong>캐시 저장, 클라이언트 암호화 및 접근 제한 등</strong>의 기능을 제공한다.
      </li>
      <li>
        <strong>게이트웨이</strong>는 일반적으로 <strong>네트워크 간의 통신</strong>을 가능케 하는 입구 역할을 하는 하드웨어 혹은 소프트웨어를 의미한다.
      </li>
      <li>
        쉽게 말해 게이트웨이(gateway)는 네트워크 외부에서 보면 <strong>오리진 서버</strong>와 같이 보이고, 게이트웨이 내부에서는 오리진 서버에 요청을 전달하는 <strong>중개자의 역할을 수행</strong>한다.
      </li>
    </ul>
</ul>

<br><br>

<h1>2. 안전성을 위한 기술</h1>
<ul>
  <li>
    <strong>암호화(encryption)</strong>는 원문 데이터를 알아볼 수 없는 형태로 변경하는 것을, <strong>복호화(decryption)</strong>은 암호화된 데이터를 원문 데이터로 돌리는 과정을 의미한다.
  </li>
  <li>
    암호화와 복호화는 안전한 데이터 송수신뿐만 아니라 <strong>인증서 기반의 검증</strong>도 가능하게 한다.
  </li>
</ul>

<br>

<h2>2-1. 암호화 인증서</h2>
<h3>2-1-1. 대칭 키 암호화 방식과 공개 키 암호화 방식</h3>
<ul>
  <li>
    <strong>키(key)</strong>는 컴퓨터 보안에서 언뜻 보면 <strong>무작위해 보이는 문자열</strong>처럼 생겼다.
  </li>
  <li>
    키와 원문 데이터에 수학적 연산 과정을 거치면 암호문이 되며 이 수학적 연산 과정을 <strong>암호화 알고리즘</strong>이라 한다.
  </li>
    <ul>
      <li>
        암호문은 수진자 측에서 복호화하면 원문 메시지를 얻을 수 있다.
      </li>
    </ul>
  <li>
    주고받은 데이터를 암호화하고 복호화하는 방법에는 <strong>대칭 키 암호화</strong>와 <strong>비대칭 키 암호화</strong>라는 두 가지 방식이 있다.
  </li>
  <li>
    <strong>대칭 키 암호화(symmetric key cryptography)</strong>는 암호화와 복호화에 <strong>동일한 키</strong>를 사용한다.
  </li>
    <ul>
      <li>
        단, 대칭 키 암호화 방식은 암호화와 복호화에 <strong>동일한 키</strong>를 사용하기 때문에 <strong>키가 유출</strong>되면 안되며 따라서 <strong>키를 안전하게 전달하는 방법</strong>이 필요하다.
      </li>
      <li>
        하지만 키를 안전하게 전달할 수 있는 방법이 있다면 해당 방법으로 메시지를 주고받으면 되기 때문에 굳이 암호화를 사용할 필요가 없다.
      </li>
    </ul>
  <li>
    비대칭 키 암호화(asymmetric key cryptography) 혹은 공개 키 암호화(public key cryptography)는 암호화를 위한 키와 복호화를 위한 <strong>키가 다르다</strong>.
  </li>
    <ul>
      <li>
        한 개의 키로 암호화를 했다면 다른 키로 복호화를 하는 방법이다. 이때 한 쌍의 키를 각각 <strong>공개 키(public key)</strong>와 <strong>개인 키(private key)</strong>라 부른다.
      </li>
      <li>
        한 개의 키로 다른 키를 유추할 수는 없다.
      </li>
      <li>
        메시지를 보내는 호스트가 공개키를 함께 보내면 메시지를 받고 반환하는 호스트는 받은 공개 키로 결과를 암호화해서 보낸다. 그럼 다시 받는 호스트는 가지고 있단 개인 키로 암호화된 메시지를 복호화한다.
      </li>
    </ul>
  <li>
    대칭 키 암호화 방식은 키를 안전하게 전송하기는 어렵지만, 적은 부하 덕에 암호화 및 복호화를 빠르게 수행할 수 있다. 반면 공개 키 암호화는 키를 안전하게 공유할 수 있지만, 암호화와 복호화에 부하가 발생한다는 장단점이 존재한다.
  </li>
    <ul>
      <li>
        두 방식의 장단점을 고려하여 <strong>세션 키(session key)</strong>를 이용하는 방식이 있다.
      </li>
      <li>
        세션 키란 <strong>대칭 키</strong>를 <strong>공개 키</strong>로 암호화하고 <strong>개인 키</strong>로 암호화된 대칭 키를 복호화하는 방법이다.
      </li>
    </ul>
</ul>

<h3>2-1-2. 인증서와 디지털 서명</h3>
<ul>
  <li>
    네트워크에서 <strong>인증서(certificate)</strong>의 의미는 <strong>공개 키 인증서(public key certificate)</strong>를 의미한다. 이는 <strong>공개 키와 공개 키의 유효성</strong>을 집증하기 위한 <strong>전자 문서</strong>이다.
  </li>
    <ul>
      <li>
        일반적인 경우로 공개 키만 전달되면 전송 도중 메시지가 조작되지는 않았는지 확신하기 어렵다. 따라서 이 경우 웹 서버는 공개 키에 더하여 생성 주체, 조작여부, 유효 기간 등을 포함하여 인증서를 전송한다.
      </li>
    </ul>
  <li>
    인증서는 <strong>인증 기관(CA; Certification Authority)</strong>이라는 제3의 기관에서 발급한다. 인증 기관을 통해서 인증서의 발급, 검증, 저장과 같은 역할을 할 수 있다.
  </li>
    <ul>
      <li>
        전 세게적으로 다양한 CA들이 존재하며 대표적으로 IdenTrust, DigiCert, GlobalSign 등이 있다.
      </li>
    </ul>
  <li>
    CA가 발급한 인증서에는 공개 키 인증서가 진짜임을 보증하는 <strong>서명 값(signature)</strong>이 있으며 클라이언트는 이 서명 값으로 인증서를 검증할 수 있다.
  </li>
  <li>
    서명 값이 붙은 인증서를 전달받은 후 가장 처음하는 일은 <strong>서명 값과 인증서를 분리</strong>하는 것이다.
  </li>
    <ul>
      <li>
        서명 값은 CA의 공개 키로 복호화 할 수 있으며 결과로 <strong>인증서에 대한 해시 값</strong>을 얻을 수 있다.
      </li>
      <li>
        다음 인증서 데이터에 대한 해시 값을 직접 구하여 앞서 복호화한 해시 값과 비교하면 같은 데이터인지 확인할 수 있다.
      </li>
      <li>
        이렇게 개인 키로 암호화된 메시지를 공개 키로 보호화하여 신원을 증명하는 절차를 <strong>디지털 서명(digital signature)</strong>이라 한다.
      </li>
    </ul>
</ul>

<h4>해시 값이란?</h4>
<ul>
  <li>
    해시 값은 <strong>해시 함수</strong>를 적용시킨 결괏값을 의미한다.
  </li>
    <ul>
      <li>
        해시 함수란 임의의 길이의 데이터를 <strong>고정된 길이의 데이터</strong>로 변화해 주는 함수를 의미한다.
      </li>
      <li>
        대표적인 해시 함수로 MD5, SHA-1, SHA-2(SHA-256, SHA-384, SHA-512)등이 있다.
      </li>
    </ul>
  <li>
    해시 함수는 <strong>입력 데이터</strong>가 조금만 달라져도 완전히 <strong>다른 결과</strong>가 나온다는 특징이 있다.
  </li>
    <ul>
      <li>
        해시 함수와 해시 값은 입력값의 변화에 매우 민감하기 때문에 주로 <strong>데이터 변조 여부</strong>를 검사하는 데 사용된다.
      </li>
      <li>
        보내고자 하는 데이터와 해당 함수의 해시 값을 같이 받아 해시 값을 통해 해시를 계산하여 결과르 비교하면 전송 도중 데이터의 변조나 소실을 확인할 수 있다.
      </li>
    </ul>
</ul>

<br>

<h2>2-2. HTTPS: SSL과 TLS</h2>
<ul>
  <li>
    대칭 키 암호화와 공개 키 암호화 방식 그리고 공개 키 인증서를 기반으로 하는 프로토콜로 <strong>SSL(Secure Sockets Layer)</strong>과 <strong>TLS(Transport Layer Security)</strong>가 있다.
  </li>
    <ul>
      <li>
        SSL과 TSL는 인증과 암호화를 수행하는 프로토콜이다.
      </li>
      <li>
        TLS는 SSL을 계승한 프로토콜이다. 초기 SSL 2.0과 SSL 3.0을 거쳐 TLS 1.0, TLS 1.1, TLS 1.2, TLS 1.3이 순차적으로 출시되었다.
      </li>
    </ul>
  <li>
    SSL/TLS를 사용하는 대표적인 프로토콜은 <strong>HTTPS(HTTP over TLS)</strong>이다. HTTPS는 HTTP 메시지의 안전한 송수신을 위해 개발된 프로토콜이다.
  </li>
  <li>
    TLS 1.3을 기반으로 HTTPS가 어떻게 동작하는지를 살펴보면 HTTPS 메시지는 크게 다음과 같은 단계를 거쳐 송수신된다.
  </li>
    <ol>
      <li>
        TCP 쓰리 웨이 핸드셰이크
      </li>
        <ul>
          <li>
            SYN, SYN + ACK, ACK 플래스가 설정된 TCP 세그먼트를 주고받는다.
          </li>
        </ul>
      <li>
        TLS 핸드셰이크
      </li>
        <ul>
          <li>
            핵심은 두 가지이다. 하나는 암호화 통신을 위한 <strong>키를 교환</strong>한다는 것이고, 다른 하나는 <strong>인증서 송수신과 검증</strong>이 이루어진다는 점이다.
          </li>
          <li>
            메시지에는 TLS 버전, 사용 가능한 암호화 방식과 해시 함수, 키를 만들기 위해 사용할 클라이언트의 난수 등이 포함된다.
          </li>
          <li>
            이때 사용 가능한 암호화 방식과 해시 함수를 담은 정보를 <strong>암호 스위트(cipher suite)</strong>라 한다.
          </li>
            <ul>
              <li>
                TLS_AES_128_GCM_SHA256; 'TLS_AES_128_GCM'은 암호화 알고리즘, 'SHA256'은 해시 함수이다.
              </li>
            </ul>
          <li>
            서버 또한 동일하게 필요한 정보를 담아 메시지를 보내며 이렇게 암호화된 통신을 위해 사전 협의해야 할 정보들이 결정되며 암호문을 주고받을 수 있게 된다.
          </li>
          <li>
            서버는 Certificate 메시지와 CertificateVerify 메시지를 전송한다.
          </li>
          <li>
            TLS 핸드셰이크는 마지막을 의미하는 Finished 메시지를 주고받으며 TLS 1.3에서는 Finished 메시지와 함께 암호화된 메시지(Application Data)를 전송할 수 있다.
          </li>
        </ul>
      <li>
        암호화된 메시지 송수신
      </li>
    </ol>
</ul>

<br><br>

<h1>3. 무선 네트워크</h1>
<ul>
  <li>
    유선 네트워크와 관련된 연결 매체와 표준, 네트워크 장비가 있듯이 무선 네트워크에도 <strong>전파</strong>라는 연결 매체, <strong>802.11</strong>이라는 표준과 그에 기반한 <strong>Wi-Fi</strong> 기술 그리고 <strong>AP</strong>라는 장비가 있다.
  </li>
</ul>

<br>

<h2>3-1. 전파와 주파수</h2>
<ul>
  <li>
    <strong>전파(radio wave)는 약 3kHz부터 3THz 사이의 진동수를 갖는 <strong>전자기파</strong>이다. 쉽게 말하면 <strong>눈에 보이지 않는 전자기파의 일종</strong>이라 볼 수 있다.
  </li>
    <ul>
      <li>
        전파는 대부분 인위적 및 자연적으로 생성되고 관측된다.
      </li>
    </ul>
  <li>
    많은 기기가 전파를 통해 통신을 하면 서로 다른 전파 신호가 같은 공간에 혼재할 수 있는데 이를 구분하기 위해서 통신에서 사용되는 전파에는 <strong>주파수 대역</strong>이 미리 정해져 있다.
  </li>
    <ul>
      <li>
        어떤 주파수 대역을 사용할지는 나라마다 다르다.
      </li>
      <li>
        전파를 통해 <strong>무선으로 정보</strong>를 전송할 수 있고 전파 통신을 위한 <strong>주파수 대역</strong>이 정해져 있는 것이다.
      </li>
    </ul>
  <li>
    전파는 자연적으로도 발생할 수 있기 때문에 번개, 태양 활동 등으로 발생하는 전파의 주파수가 할당된 주파수 대역과 겹치면 <strong>통신 중 잡음</strong>이 발생할 수 있다.
  </li>
</ul>

<br>

<h2>3-2. 와이파이와 802.11</h2>
<ul>
  <li>
    오늘날 LAN 환경에서의 유선 통신은 <strong>IEEE 802.3</strong>으로 표준화 되어 있으며 다양한 버전이 존재한다. 이때 IEEE 802.11 표준은 대부분 <strong>2.4GHz</strong>, <strong>5GHz</strong> 대역을 사용하기 때문에 무선 네트워크를 사용하기 위해 와이파이를 선택할 때 <strong>2.4G(2.4GHz)</strong>, <strong>5G(5GHz)</strong>라는 글귀가 자주 보이는 것이다.
  </li>
  <li>
    IEEE 802.3 버전에 따라 지원되는 네트워크 장비의 종류와 속도 등이 달라질 수 있듯 <strong>무선 통신 규격인 IEEE 802.11 버전</strong>에 따라 사용되는 주파수뿐만 아니라 전송 속도, 대역폭, 전송 가능 거리 등도 달라질 수 있다. (p411 테이블 참고).
  </li>
    <ul>
      <li>
        <strong>변조(modulation)</strong>란 정보를 <strong>원하는 형태의 신호로 변환</strong>하는 것을, <strong>복조(demodulation)</strong>란 변조된 신호를 <strong>원래의 정보로 다시 변환</strong>하는 것을 의미한다.
      </li>
    </ul>
  <li>
    <strong>와이파이(Wi-Fi)</strong>는 IEEE 802.11 표준을 따르는 무선 LAN 기술을 가리킨다.
  </li>
    <ul>
      <li>
        어원은 본래 와이파이 얼라이언스(Wi-Fi Alliance)라는 비영리단체의 트레이드마크(브랜드) 이름이다.
      </li>
      <li>
        와이파이에는 Wi-Fi 7, Wi-Fi 6 등 구분할 수 있는 <strong>세대</strong>가 있고 각 세대는 <strong>각기 다른 IEEE 802.11 표준 규격</strong>을 준수한다.
      </li>
    </ul>
  <li>
    와이파이는 일종의 일증 마크 역할을 하며 특정 제품에 특정 와이파이 인증 마트가 붙어 있을 경우 해당 제품이 특정 <strong>IEEE 802.11 규격을 지켰음</strong>을 알 수 있고 다른 제품과의 <strong>호환성</strong>도 알 수 있다.
  </li>
    <ul>
      <li>
        무선 LAN 제품을 개발한 회사는 인증 시험을 거쳐 Wi-Fi 인증과 인증 로고 사용 권한을 갖는다.
      </li>
    </ul>
  <li>
    같은 주파수라도 <strong>별개의 무선 네트워크</strong>들이 존재하여 서로 간섭이 발생할 수 있다. 이러한 문제를 방지하기 위해 <strong>채널(channel)</strong>이라 불리는 <strong>하위 주파수 대역</strong>으로 한 번 더 세분화되어 <strong>채널 대역에서 통신</strong>이 이루어진다.
  </li>
    <ul>
      <li>
        채널은 일반적으로 자동으로 설정되지만, 수동으로 설장할 수도 있다. 
      </li>
      <li>
        가급적 같은 공간 내에서는 간섭을 일으키지 않는 채널을 이용하는 것이 좋다.
      </li>
    </ul>
</ul>

<h4>2.4GHz 와이파이 vs 5GHz 와이파이 무엇이 더 좋은가?</h4>
<ul>
  <li>
    2.4GHz와 5GHz 중 무엇이 더 좋은가는 상황에 따라 다르다.
  </li>
    <ul>
      <li>
        5GHz 와이파이는 2.4GHz 와이파이에 비해 일반적으로 <strong>송수신 속도</strong>가 빠르지만 <strong>장애물의 영향</strong>을 크게 받는다는 단점이 있다. 2.4GHz는 그 반대이다.
      </li>
    </ul>
  <li>
    속도와 장애물의 영향에 차이가 생기는 것은 <strong>회절성</strong> 때문이다. 회절성이란 파동이 장애물이나 좁은 틈읊 통과할 때 <strong>파동이 뒤편까지 전파</strong>되는 현상을 의미한다. (소리와 빛도 동일).
  </li>
</ul>

<br>

<h2>3-3. AP와 서비스 셋</h2>
<ul>
  <li>
    무선 네트워크를 생성하기 위해서는 무선 액세스 포인트라는 네트워크 장비 <strong>AP(Access Point)</strong>가 필요하다. AP는 무선 통신 기기들을 연결하여 무선 네트워크를 구성하는 장치이다.
  </li>
    <ul>
      <li>
        일반적으로는 AP에 유선 연결 매체를 연결할 수 있는 지점이 함께 제공되어 유무선 모두 담당할 수 있다.
      </li>
    </ul>
  <li>
    AP를 경유하여 통신이 이루어지는 네트워크 통신 방식을 <strong>인프라스트럭처 모드(infrastructure mode)</strong>라 한다.
  </li>
    <ul>
      <li>
        오늘날 많은 무선 LAN이 AP가 중개하는 인프라스트럭처 모드로 동작한다.
      </li>
      <li>
        AP의 간섭 없이 호스트 간에 일대일로 통신하는 무선 통신 모드도 있으며 이를 애드 혹 모드(Ad Hoc mode)라 한다.
      </li>
    </ul>
  <li>
    무선 네트워크를 이루는 AP와 여러 장치들의 집합은 <strong>서비스 셋(service set)</strong>이라 부른다.
  </li>
  <li>
    각기 다른 서비스 셋을 구분하는 수단으로는 <strong>서비스 셋 식별자(SSID; Service Set Identifier)</strong>를 사용한다.
  </li>
    <ul>
      <li>
        와이파이의 이름 자체가 SSID이다.
      </li>
    </ul>
  <li>
    AP는 자신의 존재를 지속적으로 외부에 알리지 않으면 호스트는 연결 가능한 무선 네트워크가 존재한다는 것을 알 수 없기 때문에 <strong>지속적으로 자신의 존재를 알려야 한다</strong>.
  </li>
    <ul>
      <li>
        따라서 AP는 불특정 다수 모주에게 자신을 알리는 <strong>브로드캐스트 메시지</strong>를 주기적으로 전송하며 이를 <strong>비컨 프레임(beacon frame)</strong>이라 한다.
      </li>
      <li>
        비컨 프레임에는 SSID와 AP의 MAC 주소 등이 포함되어 있다.
      </li>
      <li>
        즉 사용자의 장치에 와이파이를 연결하고자 할 때 연결 가능한 와이파이 목록이 뜨는 것은 장치가 AP로부터 비컨 프레임을 받았기 때문이다.
      </li>
    </ul>
</ul>

<h4>BSS와 ESS는 무엇인가요?</h4>
<ul>
  <li>
    인프라스트럭처 모드로 구성된 무선 LAN은 <strong>하나 이상의 AP</strong>로 구성된다.
  </li>
    <ul>
      <li>
        하나의 AP로 구성된 무선 LAN을 <strong>BSS(Basic Service Set)</strong>, 여러 AP로 구성된 무선 LAN을 <strong>ESS(Extended Service Set)</strong>라 한다.
      </li>
    </ul>
</ul>