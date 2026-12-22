> ※ 저는 2020년 설립된 제조 AI 기업 인터엑스(INTERX)에서 서비스기획을 담당하는 책임연구원입니다. 이 글은 학술 논문·공식 문서 등 공개 자료를 바탕으로 개인적으로 정리한 내용이며, 회사 공식 입장과는 다를 수 있습니다. 특정 장비·솔루션 제품은 다루지 않습니다.

&nbsp;**불량 데이터가 적을 때 제조 AI는 크게 다섯 가지 방법으로 학습을 준비합니다.**

1. &nbsp;비지도 이상 탐지(unsupervised anomaly detection): 정상 데이터만 배워 '평소와 다른 것'을 찾는 이상 탐지
2. &nbsp;데이터 증강(data augmentation): 있는 데이터를 회전·색 변환 등으로 늘리는 방법
3. &nbsp;합성 불량(synthetic defect): 정상 이미지에 인위적으로 결함을 만들거나 생성하는 방법
4. &nbsp;소수 샘플 학습(few-shot learning): 적은 예시로 새로운 문제에 맞추는 방법
5. &nbsp;능동 학습(active learning): 모델이 헷갈리는 샘플부터 사람이 확인해 라벨을 모으는 방법, 그리고 준지도 학습(semi-supervised learning, 라벨 없는 데이터도 함께 쓰는 학습)

&nbsp;제조 현장의 광학 검사(optical inspection, 카메라 검사)는 지도 학습(supervised learning, 정답이 붙은 데이터로 배우는 학습)에 쓸 불량 샘플이 부족하거나, 어떤 결함이 나타날지 모르는 경우가 많다고 정리돼 있습니다(Bergmann 외, IJCV 2021). 그래서 한 가지 방법보다, 우리 라인에 어떤 데이터가 얼마나 있는지부터 보고 방법을 고르는 편이 좋습니다.

&nbsp;먼저 알아 둘 세 가지입니다.

- &nbsp;**비지도 이상 탐지(unsupervised anomaly detection)** = 결함 없는 정상 데이터만 학습해, 정상에서 벗어난 것을 이상으로 찾는 방식(정상 데이터만 배우는 이상 탐지). 논문에서는 새로운 것을 찾는 탐지, 튀는 값을 찾는 탐지, 정상 한 가지만 배우는 분류 같은 이름도 거의 같은 뜻으로 쓰임
- &nbsp;**데이터 증강(data augmentation)** = 회전·뒤집기·색 변환·이미지 혼합 등으로 있는 데이터를 변형해 학습 데이터를 늘리는 방법
- &nbsp;**미검·과검** = 미검은 불량을 놓치는 것(거짓 음성, false negative), 과검은 정상품을 불량으로 거르는 것(거짓 양성, false positive)

<figure><img src="/assets/few-defect-data-manufacturing-ai.jpg" alt="작은 로봇이 정상 제품이 줄지어 놓인 검사대 앞에서 드물게 섞인 불량품 몇 개를 살펴보는 그림" width="1280" height="720" loading="lazy"><figcaption>불량이 드물수록, 있는 정상 데이터와 적은 불량 샘플을 어떻게 쓸지부터 정해야 합니다</figcaption></figure>

## 한눈에 보기: 불량 데이터가 적을 때 쓰는 다섯 가지 방법

| 방법 | 무엇을 하나 | 필요한 데이터 | 장점 | 주의할 점 |
|---|---|---|---|---|
| ① 비지도 이상 탐지(unsupervised anomaly detection, 정상 데이터만 배우는 이상 탐지) | 정상만 학습해 '평소와 다른 것'을 찾고 위치를 표시 | 정상 데이터(불량 라벨 불필요) | 불량 샘플이 없어도 시작 가능 | 이상 여부는 알려 주지만 불량 종류 구분은 따로 필요 |
| ② 데이터 증강(data augmentation) | 회전·색 변환·혼합 등으로 있는 데이터를 변형해 늘림 | 늘릴 원본 데이터 | 가진 데이터의 변형에 강해짐 | 원래 데이터에 없는 불량 유형까지 만들어 주지는 못함 |
| ③ 합성 불량(synthetic defect) 생성 | 정상 이미지에 인위적 결함을 넣거나 생성적 적대 신경망(GAN, generative adversarial network, 가짜 이미지를 만들어 내는 AI)·확산 모델(diffusion model, 무작위 노이즈에서 출발해 노이즈를 조금씩 걷어 내며 이미지를 만들어 내는 AI)로 불량 이미지를 생성 | 정상 데이터, 방식에 따라 소수의 실제 불량 | 부족한 불량 샘플을 보완 | 실제처럼 보이는지·위치 표시가 맞는지 확인 필요, 실제 불량으로 배울 때보다 못한 학습 재료가 될 수 있음 |
| ④ 소수 샘플 학습(few-shot learning) | 미리 배운 지식을 활용해 적은 예시로 새로운 문제에 맞춤 | 적은 수의 예시(정상 몇 장만 쓰는 연구도 있음) | 데이터가 적은 새로운 문제에 빠르게 대응하려는 접근 | 일반적인 기계 학습(machine learning) 개념이라 제조 현장 적용은 따로 검증 필요 |
| ⑤ 라벨 모으기: 능동 학습(active learning)·준지도 학습(semi-supervised learning) | 모델이 헷갈리는 샘플부터 사람이 정답 표시(라벨)를 달고, 라벨 없는 데이터도 활용 | 라벨을 달 사람·기준, 라벨 없는 데이터 | 적은 라벨로 성능 향상을 노림 | 라벨 기준 통일과 전문가 검토 필요 |

&nbsp;※ 표는 아래 출처를 바탕으로 한 개인 정리입니다. 실제 라인에서는 여러 방법을 함께 쓰는 경우가 많습니다.

## 검증할 때 꼭 지킬 세 가지

| 주의점 | 왜 | 근거 |
|---|---|---|
| 나누고 나서 증강·오버샘플링(oversampling, 적은 쪽 데이터를 늘려 채우기) | 데이터를 나누기 전에 증강·오버샘플링을 하면 학습용으로 만든 데이터가 시험 데이터에 섞여 성능이 부풀려질 수 있음 | scikit-learn 공식 문서, Kapoor·Narayanan(2023) |
| 실제 현장 데이터로 평가 | 학습·검증·시험 데이터를 나누고(예: 50~70 / 15~30 / 15~30%), 실제 현장 데이터로 평가하도록 권고 | Carvalho 외(2023) |
| 미검·과검을 따로 보기 | 불량이 드문 데이터는 불균형이 커서 정확도 하나로는 판단하기 어렵고, 공정마다 줄여야 할 오류가 다름 | Bergmann 외(IJCV 2021), Carvalho 외(2023), Hütten 외(2024) |

## 자주 묻는 질문 (FAQ)

### Q1. 불량 데이터가 적을 때 제조 AI는 어떻게 학습하나요?

&nbsp;**정상 데이터로 이상을 찾거나, 있는 데이터를 늘리거나, 적은 라벨을 효율적으로 모으는 방법을 씁니다.** 제조 광학 검사(optical inspection)는 지도 학습(supervised learning)에 쓸 불량 샘플이 부족하거나 어떤 결함이 나올지 모르는 경우가 많다고 정리돼 있습니다(Bergmann 외, IJCV 2021). 그래서 아래 방법을 상황에 맞게 고르거나 섞습니다.

1. &nbsp;비지도 이상 탐지(unsupervised anomaly detection, 정상 데이터만 배우는 이상 탐지)
2. &nbsp;데이터 증강(data augmentation): 회전·색 변환 등으로 데이터를 늘리는 방법
3. &nbsp;합성 불량(synthetic defect): 인위적 결함이나 생성 모델(generative model)로 불량을 만드는 방법
4. &nbsp;소수 샘플 학습(few-shot learning): 적은 예시로 새로운 문제에 맞추는 방법
5. &nbsp;능동 학습(active learning, 모델이 헷갈리는 것부터 라벨을 모으는 방법)과 준지도 학습(semi-supervised learning, 라벨 없는 데이터를 쓰는 방법)

&nbsp;위 비교표를 참고하세요. 어떤 데이터를 먼저 준비할지는 [AI 도입 전 준비할 데이터 5가지](https://blog.naver.com/sangza40/224451245938)에 정리했습니다.

### Q2. 정상 데이터만으로도 불량을 찾을 수 있나요?

&nbsp;**네, 비지도 이상 탐지(unsupervised anomaly detection, 정상 데이터만 배우는 이상 탐지)가 있습니다.** 산업 검사용 공개 성능 비교 데이터셋(벤치마크, benchmark)인 MVTec AD는 고해상도 컬러 이미지 5,354장을 15개 범주로 나누고, 학습용에는 결함 없는 정상 이미지만, 시험용에는 이상 이미지와 정상 이미지를 함께 담았습니다. 긁힘·찍힘·오염·구조 변화 등 70종 이상의 결함이 있고, 모든 이상에 점을 하나하나 찍은 수준(픽셀 단위)으로 정답 영역이 표시돼 있습니다. 이미지를 잘게 나눈 정상 조각의 특징을 기억해 두는 방식, 정상 조각 특징이 어떻게 퍼져 있는지(분포)를 정리해 두는 방식 같은 방법이 이런 설정에서 연구됐습니다.

&nbsp;다만 이런 결과는 공개 벤치마크(benchmark)에서의 연구 결과이므로 현장 성능으로 읽으면 안 됩니다. 산업 이상 탐지 연구를 모아 정리한 논문(Liu 외, 2023)도 공개 데이터셋 다수가 실제 생산 라인에서 나온 것이 아니라고 지적합니다. 또한 정상과 이상을 가르는 기준값은, 불량 샘플이 조금 있더라도 주어진 불량이 가능한 이상 전체를 대표한다는 보장이 없기 때문에 정상 데이터만으로 정하는 편이 낫다고 봅니다(Bergmann 외, IJCV 2021). 이는 기준값을 정하는 이야기이고, 성능 평가는 Q5처럼 실제 불량이 포함된 현장 데이터로 해야 합니다.

### Q3. 불량 이미지가 별로 없는데 AI 검사가 가능한가요? 방법별로 무엇이 다른가요?

&nbsp;**가능한 방식이 여럿 있지만, 방식마다 필요한 데이터와 약점이 다릅니다.** [AI 비전 검사 선정 기준 글](https://blog.naver.com/sangza40/224471114283)의 FAQ Q3는 이 질문에 비지도 이상 탐지(unsupervised anomaly detection)로 짧게 답했습니다. 여기서는 그 답을 방법 비교로 넓힙니다.

1. &nbsp;**비지도 이상 탐지(unsupervised anomaly detection, 정상 데이터만 배우는 이상 탐지)**: 정상품 이미지만으로 '평소와 다른 것'을 찾습니다. 불량 사진을 모으기 어려운 라인에서 시작할 수 있지만, 어떤 종류의 불량인지는 따로 판단해야 합니다(05편 FAQ Q3, Liu 외 2023).
2. &nbsp;**데이터 증강(data augmentation)**: 가진 데이터를 변형해 늘립니다. 기하 변환(geometric transformation, 회전·뒤집기처럼 모양과 위치를 바꾸는 변환), 색 공간 변환(color space transformation, 색감을 바꾸는 변환), 커널 필터(kernel filter, 흐리게 하거나 선명하게 하는 필터), 이미지 섞기, 일부를 무작위로 지우기, 생성적 적대 신경망(GAN, generative adversarial network, 가짜 이미지를 만들어 내는 AI) 등이 있습니다.
   &nbsp;다만 원래 데이터가 시험 데이터에 비해 다양성이 매우 부족하면 어떤 증강 기법도 이를 바로잡지 못하며, 증강은 학습·시험 데이터가 같은 분포에서 나왔다는, 즉 성격이 비슷한 데이터라는 가정에서 가장 잘 작동합니다(Shorten·Khoshgoftaar, 2019). 있는 데이터를 변형해 늘리는 것이지, 없는 불량 유형을 새로 만들어 주지는 않는다는 뜻입니다.
3. &nbsp;**합성 불량(synthetic defect) 생성**: 정상 이미지의 작은 조각을 잘라 다른 위치에 붙여 만든 인위적 결함으로, 정상 이미지와 바꿔 놓은 이미지를 구분하도록 학습하는 방식이 있습니다. 정상 이미지 위에 자동으로 만든 합성 이상으로 학습해, 실제 이상도 찾아내도록 하는 방식도 있습니다. 결함을 만들고 다시 지우는 과정으로 학습하는 생성적 적대 신경망(GAN) 기반 결함 합성, 여러 제품의 결함 유형을 학습해 합성하는 방식, 소수의 불량 샘플로 확산 모델(diffusion model, 무작위 노이즈에서 출발해 노이즈를 조금씩 걷어 내며 이미지를 만들어 내는 AI)을 활용해 이상 이미지를 생성하는 방식도 연구됐습니다.
4. &nbsp;**소수 샘플 학습(few-shot learning)**: 미리 배운 지식을 활용해, 샘플이 적은 새로운 문제에도 빠르게 대응하려는 접근입니다(Wang 외, 2020). 검사에서는 추가 학습 없이 정상 이미지 몇 장만으로 이상을 가려내고 위치를 찾는 연구도 있습니다. 제조 전용 개념은 아니므로 우리 라인 데이터로 따로 확인해야 합니다.
5. &nbsp;**능동 학습(active learning)·준지도 학습(semi-supervised learning)**: 아래 Q4를 참고하세요.

&nbsp;합성 불량(synthetic defect)에는 한계도 있습니다. 인위적으로 만든 학습용 정답은 보통 실제 정답보다 못하고, 인위적인 정답으로 학습한, 불량 위치를 찾아내는 모델(이미지 분할(image segmentation) 모델)은 성능이 떨어지는 경우가 많다고 정리돼 있습니다(Liu 외, 2023). 같은 정리 논문은, 합성한 이상 이미지를 쓰는 한 방식이 합성 이상이 정상과 너무 비슷하면 실패하기 쉽다고 지적하고, 확산 모델로 이상 이미지를 만드는 한 연구 논문은 기존 이상 생성 방법이 생성 결과가 진짜 같지 않거나 생성한 이상과 위치 표시(마스크)가 서로 잘 맞지 않는 문제가 있다고 설명합니다. 합성 데이터를 쓴다면 실제처럼 보이는지, 결함 위치가 맞는지부터 확인하세요.

### Q4. 불량 데이터가 너무 적을 때 제조 AI 학습용 라벨은 어떻게 모으나요?

&nbsp;**정상 데이터를 먼저 모으고, 판정이 애매한 샘플부터 사람이 확인해 라벨을 달고, 이미 가진 불량 샘플을 재활용하며, 라벨 기준을 하나로 통일하는 순서로 모으는 것을 권합니다.**

1. &nbsp;**정상 데이터 먼저 모으기**: 불량 샘플은 얻기 어렵지만 정상 샘플은 쉽게 얻을 수 있습니다(Wang 외, 2022). 정상 데이터는 이상 탐지 학습과 기준값 설정에 바로 쓸 수 있습니다.
2. &nbsp;**애매한 것부터 라벨링(능동 학습)**: 능동 학습(active learning, 모델이 헷갈리는 샘플을 골라 사람에게 라벨을 요청하는 방식)은 가능한 한 적은 샘플에 라벨을 달면서 모델 성능 향상을 최대화하려는 접근입니다(Ren 외, 2021). 이상 탐지 시스템이 이상으로 표시한 부분이, 어떤 이미지를 학습에 넣을지 알려 주는 신호가 될 수 있습니다(Bergmann 외, IJCV 2021).
3. &nbsp;**기존 불량 샘플 재활용**: 이미 가진 불량 샘플은 증강·합성의 재료로 쓰되, Q5처럼 검증용으로도 남겨 둡니다.
4. &nbsp;**라벨 기준 통일**: 결함 라벨링은 정확한 위치 표시에 전문가 수준의 정밀도가 필요해 비용이 크고, 정상품이 대부분이라 데이터가 불균형합니다(Cheng 외, 2025, 정식 출판 전 공개 논문). 누가 라벨을 달아도 같은 판정이 나오도록 기준 예시와 판정 규칙을 먼저 정하세요.
5. &nbsp;**라벨 없는 데이터 활용(준지도 학습, semi-supervised learning)**: 불량 여부가 붙지 않은 샘플도 학습에 활용하는 방법이 있습니다. 사출품 플래시 불량에서 불량 없는 샘플을 활용한 준지도 학습(semi-supervised learning) 사례는 [사출성형 불량 AI 글](https://blog.naver.com/sangza40/224463052595)에 정리했습니다.

### Q5. 불량 데이터가 적은 모델은 어떻게 검증해야 하나요?

&nbsp;**데이터를 먼저 나눈 뒤 학습 데이터에만 증강을 적용하고, 실제 불량이 포함된 현장 데이터로, 미검과 과검을 따로 평가하세요.**

- &nbsp;**나누고 나서 증강**: scikit-learn 공식 문서는 데이터 누수(data leakage, 시험에 쓸 정보가 학습 쪽에 새어 들어가는 일)의 흔한 원인으로 학습·시험 데이터를 분리해 두지 않는 것을 들고, 전처리 단계 전에 먼저 학습/시험으로 나누라고 권합니다. Kapoor·Narayanan(2023)은 17개 분야에서 누수가 발견된 294편 논문을 조사하며, 데이터를 나누기 전에 오버샘플링(oversampling)하면 학습 세트에서 만든 데이터가 시험 세트에도 들어가 둘이 완전히 분리되지 않는다고 설명합니다. 증강도 데이터를 복제·변형해 늘리는 과정이므로, 나눈 뒤 학습 데이터에만 적용하는 것이 안전합니다.
- &nbsp;**현장 데이터로 평가**: Carvalho 외(2023)는 학습/검증/시험 분리(예: 50~70 / 15~30 / 15~30%)와 실제 현장 데이터로 평가할 것을 권고하고, 불균형 때문에 정확도 대신 거짓 양성률(false positive rate)·거짓 음성률(false negative rate)을 쓰도록 합니다. 합성 불량(synthetic defect)이나 공개 벤치마크(benchmark)로 얻은 결과만으로 현장 성능을 판단하지 마세요.
- &nbsp;**미검·과검 따로 보기**: MVTec AD 확장판 논문은 시험 세트 픽셀의 2.7%만 이상으로 표시될 만큼 불균형하며, 거짓 양성률이 크면 결함 없는 부품을 잘못 불량 처리하는 양이 많아져 산업 현장에서는 불량 위치를 표시한 결과(이미지 분할(image segmentation)의 결과)가 의미를 잃는다고 설명합니다. Hütten 외(2024)도 공정마다 거짓 양성과 거짓 음성 중 무엇을 줄일지가 다르다고 정리합니다. 안전과 직결되면 미검을, 재검사 부담이 크면 과검을 더 중요하게 보는 식으로 정하세요. 지표 설명은 [AI 비전 검사 선정 기준 글](https://blog.naver.com/sangza40/224471114283)에 있습니다.

### Q6. 어떤 순서로 시작하면 좋을까요?

1. &nbsp;**목적 정하기**: 불량 여부만 가릴지, 불량 종류까지 나눌지 정하기
2. &nbsp;**데이터 현황 보기**: 정상 데이터가 얼마나 있는지, 불량 샘플이 몇 장 있는지, 라벨이 붙어 있는지(→ [AI 도입 전 준비할 데이터 5가지](https://blog.naver.com/sangza40/224451245938))
3. &nbsp;**방법 고르기**: 불량이 거의 없으면 비지도 이상 탐지(unsupervised anomaly detection, 정상 데이터만 배우는 이상 탐지)부터, 불량이 조금 있으면 증강·합성·소수 샘플 학습을 비교
4. &nbsp;**라벨 모으기**: 모델이 헷갈리는 샘플부터 사람이 확인하고, 라벨 기준을 통일(Q4)
5. &nbsp;**나누고 나서 증강**: 학습/검증/시험을 먼저 나누고, 증강·오버샘플링은 학습 데이터에만(Q5)
6. &nbsp;**현장 데이터로 평가하고 반복**: 실제 불량이 포함된 데이터로 미검·과검을 따로 보고, 이상 탐지가 표시한 샘플을 다시 라벨링해 데이터를 쌓기

&nbsp;공개 데이터로 방법 자체를 연습해 보려면 [제조 AI 연습용 공개 데이터셋 글](https://blog.naver.com/sangza40/224520559636)을 참고하세요.

&nbsp;다만 공개 데이터셋에는 비상업 라이선스가 붙은 경우도 있으니 이용 조건을 확인하세요(예: MVTec AD는 CC BY-NC-SA 4.0).

## 함께 읽기
- &nbsp;AI 도입 전 준비할 데이터 5가지: https://blog.naver.com/sangza40/224451245938
- &nbsp;사출성형 불량, AI는 어떻게 원인을 찾을까?: https://blog.naver.com/sangza40/224463052595
- &nbsp;AI 비전 검사 솔루션 선정 기준: https://blog.naver.com/sangza40/224471114283
- &nbsp;품질 예측 AI란?: https://blog.naver.com/sangza40/224502815140
- &nbsp;제조 AI 연습용 공개 데이터셋 어디서 구할까?: https://blog.naver.com/sangza40/224520559636

## 참고 자료
- &nbsp;Bergmann P., Fauser M., Sattlegger D., Steger C., 「MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection」, CVPR 2019: https://openaccess.thecvf.com/content_CVPR_2019/html/Bergmann_MVTec_AD_--_A_Comprehensive_Real-World_Dataset_for_Unsupervised_Anomaly_CVPR_2019_paper.html
- &nbsp;Bergmann P., Batzner K., Fauser M., Sattlegger D., Steger C., 「The MVTec Anomaly Detection Dataset: A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection」, International Journal of Computer Vision 129, 1038–1059 (2021): https://link.springer.com/article/10.1007/s11263-020-01400-4
- &nbsp;Roth K. 외, 「Towards Total Recall in Industrial Anomaly Detection」(PatchCore), CVPR 2022: https://arxiv.org/abs/2106.08265
- &nbsp;Defard T. 외, 「PaDiM: a Patch Distribution Modeling Framework for Anomaly Detection and Localization」, ICPR 2020 워크숍: https://arxiv.org/abs/2011.08785
- &nbsp;Liu J. 외, 「Deep Industrial Image Anomaly Detection: A Survey」, arXiv:2301.11514 (2023): https://arxiv.org/abs/2301.11514
- &nbsp;Shorten C., Khoshgoftaar T. M., 「A survey on Image Data Augmentation for Deep Learning」, Journal of Big Data 6 (2019): https://journalofbigdata.springeropen.com/articles/10.1186/s40537-019-0197-0
- &nbsp;Li C.-L. 외, 「CutPaste: Self-Supervised Learning for Anomaly Detection and Localization」, CVPR 2021: https://arxiv.org/abs/2104.04015
- &nbsp;Zavrtanik V., Kristan M., Skočaj D., 「DRÆM – A discriminatively trained reconstruction embedding for surface anomaly detection」, ICCV 2021: https://arxiv.org/abs/2108.07610
- &nbsp;Zhang G. 외, 「Defect-GAN: High-Fidelity Defect Synthesis for Automated Defect Inspection」, WACV 2021: https://arxiv.org/abs/2103.15158
- &nbsp;Wang R. 외, 「Defect Transfer GAN: Diverse Defect Synthesis for Data Augmentation」, BMVC 2022: https://arxiv.org/abs/2302.08366
- &nbsp;Hu T. 외, 「AnomalyDiffusion: Few-Shot Anomaly Image Generation with Diffusion Model」, AAAI 2024: https://ojs.aaai.org/index.php/AAAI/article/view/28696
- &nbsp;Cheng Y. 외, 「A Comprehensive Survey for Real-World Industrial Defect Detection: Challenges, Approaches, and Prospects」, arXiv:2507.13378 프리프린트 (2025): https://arxiv.org/abs/2507.13378
- &nbsp;Jeong J. 외, 「WinCLIP: Zero-/Few-Shot Anomaly Classification and Segmentation」, CVPR 2023: https://arxiv.org/abs/2303.14814
- &nbsp;Wang Y., Yao Q., Kwok J. T., Ni L. M., 「Generalizing from a Few Examples: A Survey on Few-Shot Learning」, ACM Computing Surveys 53 (2020): https://arxiv.org/abs/1904.05046
- &nbsp;Ren P. 외, 「A Survey of Deep Active Learning」, ACM Computing Surveys 54 (2021): https://arxiv.org/abs/2009.00236
- &nbsp;scikit-learn, 「Common pitfalls and recommended practices」 §12.2 Data leakage: https://scikit-learn.org/stable/common_pitfalls.html
- &nbsp;Kapoor S., Narayanan A., 「Leakage and the reproducibility crisis in machine-learning-based science」, Patterns 4, 100804 (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10499856/
- &nbsp;Carvalho P., Durupt A., Grandvalet Y., 「A Review of Benchmarks for Visual Defect Detection in the Manufacturing Industry」, arXiv:2305.13261 (2023): https://arxiv.org/abs/2305.13261
- &nbsp;Hütten N. 외, 「Deep Learning for Automated Visual Inspection in Manufacturing and Maintenance: A Survey of Open-Access Papers」, Applied System Innovation 7(1) 11 (2024): https://www.mdpi.com/2571-5577/7/1/11

&nbsp;*필자는 인터엑스에서 서비스기획을 담당하는 책임연구원이며, 이 글은 공개 자료에 기반한 개인 정리입니다.*

## 용어집

- &nbsp;비지도 이상 탐지 (unsupervised anomaly detection): 결함 없는 정상 데이터만 학습해, 정상에서 벗어난 것을 이상으로 찾는 방식입니다.
- &nbsp;지도 학습 (supervised learning): 정답(라벨)이 붙은 데이터로 배우는 학습입니다.
- &nbsp;준지도 학습 (semi-supervised learning): 라벨이 있는 데이터와 라벨 없는 데이터를 함께 써서 배우는 학습입니다.
- &nbsp;능동 학습 (active learning): 모델이 헷갈리는 샘플을 골라 사람에게 라벨을 요청하는 방식입니다.
- &nbsp;소수 샘플 학습 (few-shot learning): 미리 배운 지식을 활용해 적은 예시로 새로운 문제에 맞추는 학습입니다.
- &nbsp;데이터 증강 (data augmentation): 회전·뒤집기·색 변환 등으로 있는 데이터를 변형해 학습 데이터를 늘리는 방법입니다.
- &nbsp;합성 불량 (synthetic defect): 정상 이미지에 인위적으로 결함을 만들거나 생성한 불량입니다.
- &nbsp;기하 변환 (geometric transformation): 회전·뒤집기처럼 모양과 위치를 바꾸는 변환입니다.
- &nbsp;색 공간 변환 (color space transformation): 이미지의 색감을 바꾸는 변환입니다.
- &nbsp;커널 필터 (kernel filter): 이미지를 흐리게 하거나 선명하게 하는 필터입니다.
- &nbsp;생성 모델 (generative model): 실제 데이터와 비슷한 새로운 데이터를 만들어 내는 모델입니다.
- &nbsp;생성적 적대 신경망 (GAN, generative adversarial network): 가짜 이미지를 만들어 내는 AI입니다.
- &nbsp;확산 모델 (diffusion model): 무작위 노이즈에서 출발해 노이즈를 조금씩 걷어 내며 이미지를 만들어 내는 AI입니다.
- &nbsp;오버샘플링 (oversampling): 적은 쪽 데이터를 늘려 채우는 방법입니다.
- &nbsp;데이터 누수 (data leakage): 시험에 쓸 정보가 학습 쪽에 새어 들어가는 일입니다.
- &nbsp;광학 검사 (optical inspection): 카메라로 하는 검사입니다.
- &nbsp;거짓 양성 (false positive): 정상품을 불량으로 잘못 판정하는 오류로, 과검에 해당합니다.
- &nbsp;거짓 음성 (false negative): 불량을 정상으로 잘못 판정하는 오류로, 미검에 해당합니다.
- &nbsp;이미지 분할 (image segmentation): 이미지에서 결함 위치 같은 영역을 나누어 표시하는 것입니다.
- &nbsp;벤치마크 (benchmark): 방법들의 성능을 같은 조건에서 비교하는 시험이나 데이터셋입니다.
