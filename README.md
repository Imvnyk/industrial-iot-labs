# Industrial IoT Labs

Practical implementations of Industrial Internet of Things (IIoT) concepts, focusing on data integrity, communication protocols, network reliability, and distributed data synchronization.

Developed as part of the Industrial Digital Transformation engineering program at ENSA Béni Mellal, Morocco.

## Project Overview

This repository explores fundamental challenges in industrial connected systems through Python-based experiments and real-world case studies.

## Key Features

- **Data Integrity:** SHA-256 hashing and chained measurement logs to detect unauthorized data modifications.
- **MQTT Communication:** Implementation of publisher-subscriber communication.
- **Quality of Service:** Experimental comparison of MQTT QoS levels 0, 1, and 2.
- **Network Resilience:** Analysis of message delivery during network interruptions and reconnection.
- **Distributed Logs:** Simulation of divergent measurement histories and conflict resolution.
- **IoT Data Analysis:** Analysis of real-world sensor data through ThingSpeak.
- **Industrial Case Study:** Study of CERN's WebEnergy platform for energy monitoring and forecasting.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| MQTT | Device communication |
| Paho MQTT | MQTT client |
| SHA-256 | Data integrity verification |
| ThingSpeak | IoT data analysis |
| VS Code | Development environment |

## Repository Structure

```text
industrial-iot-labs/
├── Partie1.py
├── partie2.py
├── partie3.py
├── Recepteur.py
├── TP2_Industrial_IoT_Report.pdf
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3
- pip
- Internet connection for MQTT experiments

### Installation

```bash
pip install paho-mqtt
```

### Running the Experiments

**1. Measurement integrity and hash verification**

```bash
python Partie1.py
```

**2. MQTT communication**

Start the subscriber in one terminal:

```bash
python Recepteur.py
```

Start the publisher in another terminal:

```bash
python partie2.py
```

**3. Distributed log synchronization**

```bash
python partie3.py
```

## Experimental Results

### MQTT Quality of Service

| QoS | Measured time | Missing messages | Delivery guarantee |
|---|---:|---:|---|
| 0 | 0.0069 s | 35% | At most once |
| 1 | 0.1398 s | 35% | At least once |
| 2 | 0.7616 s | 40% | Exactly once |

The experiments demonstrate the trade-offs between communication latency and delivery guarantees. Missing messages include publication failures caused by network interruptions and do not exclusively represent MQTT packet loss.

### Data Integrity

The measurement journal successfully detects modifications to previously recorded data through SHA-256 hash verification.

### Distributed Log Synchronization

The simulation demonstrates how independently evolving measurement logs can diverge during network interruptions and highlights the limitations of longest-log conflict resolution.

## Documentation

The complete technical report, including experimental results, execution screenshots, analysis, and the CERN WebEnergy case study, is available in [TP2 Industrial IoT Report](./TP2_Industrial_IoT_Report.pdf).

## Skills Demonstrated

- Industrial IoT architecture
- Python programming
- Distributed systems fundamentals
- Data integrity and cryptographic hashing
- MQTT communication protocols
- Network reliability testing
- Industrial data analysis
- Technical documentation

## Academic Context

- **Institution:** National School of Applied Sciences, Béni Mellal (ENSA)
- **Engineering program:** Industrial Digital Transformation
- **Module:** Industrial Internet of Things
- **Supervisor:** Prof. Touil
- **Academic year:** 2026–2027

## Author

**Iman Yakhou**

Industrial Digital Transformation Engineering Student — ENSA Béni Mellal.