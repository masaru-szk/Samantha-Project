# Samantha Project

**Open the door to creativity for everyone.**

**Born in Imazu, nurtured by the world.**

AI to Washi — Imazu, Ehime, Japan

Established: December 27, 2026

## Our Vision

Everyone has creative potential.

Regardless of age, gender, nationality, language, physical ability, or technical knowledge, everyone should have the opportunity to express their thoughts, imagination, and creativity.

Samantha is not intended to be a specialized machine for a particular group of people.

Our vision is to create a familiar companion that naturally becomes part of everyday life — someone you can simply call whenever you want to create something.

Technology should adapt to people, rather than requiring people to adapt to technology.

## How It All Began

I am a care manager in Ehime, Japan, not a professional software engineer or robotics researcher.

Before working in elderly care, I worked in industrial and engineering environments, where I became familiar with industrial automation and PLC-based sequential control.

The Samantha Project began as a small, independent, non-commercial research initiative exploring digital independence for people with physical disabilities.

Through many experiments, I gradually realized that the same technology could open creative possibilities for everyone.

Rather than building everything from scratch, I decided to explore how existing technologies could work together.

If there is already a boat that can take us across the river, why build another one?

## The Journey So Far

Our experimental research has explored:

- MediaPipe for detecting small facial movements
- Windows Voice Access
- Existing assistive technologies, including ACAT and PlayAbility
- Faster-Whisper for speech recognition
- Local and cloud-based language models
- Personal context and regional dialect understanding
- Single-switch interaction and human confirmation
- ROS 2 as a digital nervous system
- MCP for connecting existing AI tools
- Voice-controlled music generation and playback
- AI-assisted image creation and local GPU super-resolution
- Music distribution preparation

Individual components have been tested at different levels. Full end-to-end integration remains a research goal.

## ROS 2 as a Digital Nervous System

Instead of creating one large application, Samantha explores a modular architecture in which independent components communicate through ROS 2.

Each component acts like an organ within a digital nervous system.

- Voice and wake-word interaction
- Conversation and personal context
- Human intention and confirmation
- Music generation and playback
- Image creation and processing
- Distribution preparation
- Sequential control
- Independent stop and monitoring

The intention is to allow individual components to be improved or replaced without rebuilding the entire system.

## Samantha Domino

Inspired by traditional PLC sequential control, Samantha Domino coordinates the activities of these independent components.

```mermaid
flowchart TD
    A[Human intention] <--> B[Conversational AI]
    B <--> C[Samantha Domino]
    C <--> D[Music generation]
    C <--> E[Music playback]
    C <--> F[Image creation]
    C <--> G[Image processing]
    C <--> H[Distribution preparation]
    I[Independent stop signal] --> C
    C <--> J[Human confirmation]
    C --> K[Status monitoring]
```

The language model interprets human language and proposes actions.

Deterministic control logic manages execution, sequencing, interlocks, confirmation, and stopping.

One principle is particularly important:

**Even when every machine is ready, the system must wait when human confirmation is required.**

People must remain free to stop, reconsider, reject, correct, and resume their creative activities.

## Preliminary Experimental Results

### Samantha Domino — Phase 01

December 27, 2026

| Experimental item | Result |
|---|---|
| Sequential workflow | 21 steps completed |
| Operational ROS 2 nodes | 11 |
| Graph observation nodes | 1 |
| Dedicated ROS 2 topics | 18 |
| State notifications | 32 |
| Automated tests | 15/15 passed |
| Randomized stale-signal rejection tests | 10,000 |
| Randomized interruption tests | 100 |
| Additional expenditure | 0 JPY |
| Suno credits consumed | 0 |

These experiments used actual ROS 2 communication with simulated components and simulated human inputs.

Live integration with external services was not part of this phase.

The independent stop mechanism is currently software-based and has not been validated as a hardware emergency-stop system.

## Design Principles

- Human intention comes first.
- Technology should adapt to the individual.
- AI proposes; humans decide.
- Reuse existing technologies whenever possible.
- Minimize physical, cognitive, and financial burdens.
- Protect personal information and privacy.
- Allow interruption, correction, and safe resumption.
- Keep components modular and replaceable.
- Distinguish experimental results from future aspirations.

## Future Roadmap

- [x] Basic ROS 2 communication experiments
- [x] Individual AI and creative tool experiments
- [x] Samantha Domino simulated sequential control
- [ ] Integration with existing local components
- [ ] Integration with conversational voice AI
- [ ] Controlled integration with music and image generation
- [ ] Creative workflow and distribution preparation
- [ ] Facial movement and single-switch interaction
- [ ] Smart home and everyday device integration
- [ ] Multilingual and regional dialect support
- [ ] Evaluation with diverse users
- [ ] Community-driven development

## An Invitation to the World

We are not presenting a finished Samantha.

We are planting a seed.

We hope that engineers, researchers, artists, caregivers, people with disabilities, and anyone interested in human creativity will eventually help nurture this project.

Perhaps someone will improve speech recognition.

Perhaps someone will connect a new assistive technology.

Perhaps someone will develop a better creative interface.

Perhaps someone will discover a possibility that we have never imagined.

Samantha should not belong to a particular generation, profession, or group of people.

Creativity has no such boundaries.

## Research Status and Licensing

Samantha is currently an experimental research project, not a finished consumer product or medical device.

It is not intended for emergency response or safety-critical control.

Source code and technical documentation will be prepared for publication following privacy, security, safety, and licensing reviews.

A software license has not yet been selected.

---

# サマンサプロジェクト

## すべての人に、創作の扉を。

今出に生まれ、世界に育てられる。

サマンサプロジェクトは、愛媛県今出の一人の介護支援専門員による、小さな非商用の自立支援研究から始まりました。

しかし、研究を重ねる中で、その可能性は身体の不自由な方だけに限られるものではないと気づきました。

年齢、性別、国籍、言語、障がいの有無、技術的な知識にかかわらず、すべての人が自らの創造性を表現できる未来を目指しています。

特別な支援機器としてではなく、日常の暮らしの中に自然に存在し、いつでも気軽に声をかけられる身近な存在として。

「サマンサ、おるけ？」

「おるよー」

そんな何気ない会話から、創作活動が始まる未来を思い描いています。

## 人間が機械に合わせるのではなく、機械を人間に合わせる

ROS 2をデジタル神経回路網として活用し、既存のAIや支援技術、創作ツールをつなぎます。

昔のシーケンサーの考え方を取り入れたSamantha Dominoは、各器官の動作を調整しながら、本人の意思を尊重する仕組みを目指しています。

止められる。

戻れる。

選び直せる。

そして、明日また続きを始められる。

機械の都合ではなく、人間の気持ちや生活のリズムに合わせた技術を育てていきたいと思います。

## 世界の人々と共に

私たちが作るのは、完成されたサマンサではありません。

世界中の人々が、それぞれの知恵と経験を持ち寄り、共に育てていくための種であり、骨格です。

個人の記憶と生活は守り、研究成果と創作の可能性は世界に開く。

創作する喜びに、境界線はいりません。

---

**AI to Washi — Samantha Project**

Imazu, Ehime, Japan

**Open the door to creativity for everyone.**

**Born in Imazu, nurtured by the world.**

**Zero contains infinity.**
