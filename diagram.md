```mermaid
[graph TD
    S1((S)) --> a1[a]
    S1 --> A1((A))
    S1 --> S4((S))

    A1 --> S2((S))
    A1 --> b1[b]
    A1 --> A2((A))

    S2 --> a2[a]

    A2 --> b2[b]
    A2 --> a3[a]

    S4 --> a4[a]

    style S1 fill:#f9f,stroke:#333,stroke-width:2px
    style A1 fill:#bbf,stroke:#333,stroke-width:2px
    style S2 fill:#f9f,stroke:#333,stroke-width:2px
    style A2 fill:#bbf,stroke:#333,stroke-width:2px
    style S4 fill:#f9f,stroke:#333,stroke-width:2px]