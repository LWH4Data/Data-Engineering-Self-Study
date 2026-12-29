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

7. Tactical 하게 개발하는 AI에게 Stratgic 하게 하기 위해 정보를 전달하는데 어려움을 느낌.
- 기존 코드베이스와 설계에 관한 정보를 전달해야하는 데 얼마나 어떻게가 문제임.
- Codex는 특히 내가 메모리 컨트롤이 안돼서 더 어렵다고 느껴짐.

8. A developer working in a particular module must understand the interface and implementation of that module, plus the interfaces of any other modules invoked by the given module. A developer should not need to understand the implementations of modules other than the one he or she is working in.
- 위 문장을 기준으로 AI가 작업할 때 설계를 하도록 할 수 있을 듯하다.

9. AI에게 informal한 정보를 어떻게 넘길 것인가.
- 도서에서는 주석을 활용하지만 이건 코딩에 있어서 좋지 못하다는 걸 이미 체감함.
- 코드 만으로 해결 가능하게 해야할 거 같음. 적어도 코드와 동기화되어 관리되는 무언가.

99. Red Flags
- Shallow Modules
- Information Leakage
- Temproal Decomposition
  - When designing modules, focus on the knowledge that's <strong>needed to perform</strong> each task, not the order in which tasks occur.
- Overexposure
  - If the API for a commonly used feature forces users to learn about other features that are rarely used, this increases the cognitive load on users who don't need the rarely used features.