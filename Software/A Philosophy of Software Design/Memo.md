1. Complexity를 점수화할 수 있을 거 같음.
- 예를 들면 token 양이나 Agent의 작업 시간 등으로.

2. Code의 작성은 쉬워야함 복잡도는 남이 볼 때 더 확인하기 쉬울 수 있음.
- 코드를 리뷰하는 Agent를 독립적으로 두는 것이 맞는 거 같음.

3. AI로 개발을 하다보면 기존 코드를 충분히 이해하지 않고 일단 구현 가능한 상태가 되면 시작한다는 느낌을 받음. APOSD 대로 계발 과정을 진행하도록 하면 해결 가능한지 확인이 필요함.
- 기술 부채를 가속화함.
- 하나의 파일에 계속해서 코드를 쌓음.
- 상태 등이 제대로 관리되지 못하고 복잡도가 지속적으로 증가함.

4. 주석은 없어야 함. (특히 시계열 정보라면).
- 이미 README.md와 주석으로 인해 AI가 치팅을 하는 문제가 있었음.
- 시간과 상관없이 고정된 내용이라면 상관없지만 시계열성 정보는 정보가 도퇴되는 경우가 많음.
- 가능한 코드만보고도 AI가 잘 이해할 수 있도록 하는 것이 중요하고 이것은 애초에 APOSD의 철학임.

5. AI가 APOSD 관점에서 tactical하게 개발한다는 느낌을 받음.
- Tactical 한 부분에 Clean Code를 활요하고
- Stragic한 부분을 APOSD로 보완하는 형태?

6. 10~20%를 design에 쓰라는 내용이 나온다.
- 이걸 스킬에 적용할 수 있을까?
- 토큰의 20%를 설계에?

7. Tactical 하게 개발하는 AI에게 Stratgic 하게 하기 위해 정보를 전달하는데 어려움을 느낌.
- 기존 코드베이스와 설계에 관한 정보를 전달해야하는 데 얼마나 어떻게가 문제임.
- Codex는 특히 내가 메모리 컨트롤이 안돼서 더 어렵다고 느껴짐.

8. A developer working in a particular module must understand the interface and implementation of that module, plus the interfaces of any other modules invoked by the given module. A developer should not need to understand the implementations of modules other than the one he or she is working in.
- 위 문장을 기준으로 AI가 작업할 때 설계를 하도록 할 수 있을 듯하다.

9. AI에게 informal한 정보를 어떻게 넘길 것인가.
- 도서에서는 주석을 활용하지만 이건 코딩에 있어서 좋지 못하다는 걸 이미 체감함.
- 코드 만으로 해결 가능하게 해야할 거 같음. 적어도 코드와 동기화되어 관리되는 무언가.

10. 큰 범위에서 general 하게 작성하고 필요할 때이 general한 것을 special하게 상속하던가해서 사용하면됨.
- 보통 특별한 상황을 고려하고 만들기 시작하면 오히려 복잡함.
- 그리고 이 경우 추후 다른 상황을 위한 걸 다시 만들어야 함.

11. 어디까지의 예외를 잡아야하는가?
- 지금 현 상황에 필요로하는 정도로만 잡으라는 조건이 예외에도 해당하는지는 좀 살펴볼 필요가 있음.

12. if 문으로 예외 처리하는걸 기본으로 하지 않기
- 이게 가장 어려운 거 같은데 tactical하게 코드를 작성하는 AI 특성상 이런 모습이 자주 나오는 것? 처럼 보임
- The best way to do this it by designing the normal case in a way that automatically handles the edge conditions without any extra code.

13. 각 모듈의 호출 횟수를 기반으로 최적화
- 이미 하고 있나?

14. Chapter 11에 Design에 대한 순서가 대략 나와 있다.

15. Chapter 12의 내용은 조금 애매하다.
- 주석과 README가 남아 있는 경우 AI가 코드를 보지 않는 경우가 있음.
- 결국 input 토큰은 코드와 주석을 나누지 않고 하나의 입력으로 전달됨. 코드만 남기는 것이 더 깔끔하다 생각함.
- 이 지점에서는 로버트 C 마틴의 방법이 더 AI에게 적합하다 판단됨.
- 근데 이걸 skill로만 두면 지침을 어기는 경우도 있어서 lint로 분리를 해야함.
- Design 내에서 documentation이 유용하긴 할 거 같음. 지금처럼 한 줄의 주석을 쓰도록 lint를 걸거나 하는 건 괜찮을까?
- 뭐가 나을지 사실 잘 모르겠다. 근본적인 문제는 AI가 주석만 보는지, 코드를 같이 보는지 알 수 없기 때문인 거 같은데 input 토큰에 대한 고려가 필요할 듯.

99. Red Flags
- Shallow Modules
- Information Leakage
- Temproal Decomposition
  - When designing modules, focus on the knowledge that's <strong>needed to perform</strong> each task, not the order in which tasks occur.
- Overexposure
  - If the API for a commonly used feature forces users to learn about other features that are rarely used, this increases the cognitive load on users who don't need the rarely used features.
- Pass-Through Method
  - A pass-Through method is one that does nothing except pass its arguments to another method, usually with the same API as the pass-through method. This typically indicates that there is not a clean division of responsibility between the classes.
- Repetition
  - If the same piece of code (or code that is almost the same) appears over and over again, that's red flag that you haven't found the right abstractions.
- Special-General Mixture
  - This red flag occurs when a general-purpose mechanism also contains code specialized for a particular use of that mechanism. This makes the mechanism more complicated and creates information leakage between the mechanism and the particular use case: future modifications to the use case are likely to require changes to the underlying mechanism as well.
- Conjoined Methods
  - It should be possible to under stand method independently. If you can't understand the implementation of one method without also understanding the implementation of another, that's a red flag. This red flag can occur in other contexts as well: if two pieces of code are physically separated, but each can only be understood by looking at the other, that is a red flag.

  