> Disclosure: I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. This article is my personal summary based on international standards, a systematic review, NIST, and a Korean government release; it does not represent my employer's official position and does not discuss specific products.

**Factory machine data is usually collected in one of three ways: changing the PLC program so the controller exports values directly, adding a gateway that converts older protocols to standard ones such as OPC UA or MQTT, or retrofitting sensors to measure values the machine does not expose.** A 2022 systematic review of legacy-system digital retrofitting (Alqoud et al., 32 papers) found that 88% of the papers used gateways as the primary hardware. For most old machines, the first step is connecting them, not replacing them.

Three terms to know first:

- **PLC**: the industrial computer that controls a machine and the primary source of settings and status values.
- **OPC UA**: an international standard (IEC 62541) for industrial information exchange that carries values together with their meaning (an information model).
- **MQTT**: a lightweight publish/subscribe messaging standard from OASIS, suited to constrained devices and limited bandwidth.

<figure><img src="/assets/factory-machine-data-collection.jpg" alt="A small robot plugs cables from an older machine and a newer machine into a small connection box, with dotted lines rising from the box to a cloud and a server shelf" width="1280" height="720" loading="lazy"><figcaption>Data collection starts by connecting old and new machines along one path</figcaption></figure>


## Five ways to collect machine data

- **Manual or spreadsheet logs**: easy to start, but delayed, incomplete, and hard to link to individual products.
- **PLC program changes**: little extra hardware, but changing control logic carries risk, and the approach suits relatively modern machines.
- **Gateways (protocol conversion)**: connect older serial or Modbus equipment to OPC UA or MQTT. They add hardware and configuration to manage.
- **Retrofitted sensors**: capture values the machine does not provide, such as temperature or pressure. They need careful placement and calibration.
- **Edge processing**: cleans and summarizes data near the line before sending it, which reduces latency and traffic but adds equipment to operate on site.

## OPC UA vs MQTT

According to the OPC Foundation, OPC UA was released in 2008 as a platform-independent, service-oriented architecture. It runs on anything from embedded microcontrollers to the cloud and includes encryption, authentication, and auditing, along with comprehensive information modeling. It is published as the IEC 62541 series, and the overview part, IEC 62541-1, became a full International Standard on 2025-12-19. OPC UA supports both client-server and publish/subscribe (PubSub) communication.

The MQTT 5.0 OASIS Standard (2019-03-07) defines MQTT as a client-server publish/subscribe messaging transport protocol that is "light weight, open, simple, and designed to be easy to implement," and ideal for M2M and IoT contexts with small code footprints or limited bandwidth.

They play different roles. OPC UA's strength is the meaning of the data: names, units, and structure. MQTT's strength is moving data lightly. In the retrofitting review, OPC-family protocols appeared in 75% of the relevant papers and MQTT in 25%.

## What about 20-year-old machines?

The review notes that legacy equipment still relies heavily on serial-based communication such as RS-422/RS-485, Modbus, and PROFIBUS. These are incompatible with IoT protocols, which creates strong demand for adapters and gateways. Modbus was the most common legacy protocol in retrofitting studies (39%). Gateways handle connectivity and protocol conversion, and sometimes edge computing. If a machine has no communication port at all, add sensors only for the values that matter for quality.

Only 12% of the reviewed papers discussed secure communication. The more you connect, the more you need access control and encryption.

## Sharing machine data with MES and AI

ISA-95 divides plant systems into business planning (Level 4, ERP), manufacturing operations (Level 3, MES), and monitoring and control (Level 2 and below). If MES and AI each pull machine data separately, the same value often ends up with different names and units. Define names, units, and time references once at the point of collection, then distribute. Korea's Ministry of SMEs and Startups said in its October 2026 strategy that it will standardize and structure manufacturing data to improve interoperability between different equipment and systems.

## FAQ

### Q1. How do you collect machine data in a factory?

**The path depends on the machine's age and communication capability.** A review by Alqoud et al. (2022, *Manufacturing Review*) groups retrofitting into three approaches: (1) "starter kit" solutions that do not connect to existing systems, (2) modifying PLC software to connect (25% of the reviewed papers; it connects directly without a gateway, but the review judges it better suited to newer machines and potentially risky), and (3) adding hardware such as gateways to integrate shop-floor operational technology (OT) with IT.

### Q2. What is OPC UA?

**An international standard for exchanging industrial data securely, together with its meaning.** According to the OPC Foundation, OPC UA, released in 2008, is a platform-independent service-oriented architecture that runs on anything from small microcontrollers to the cloud, with security features such as encryption, authentication and auditing, plus information modeling. It is also published as the IEC 62541 series, and the overview part (IEC 62541-1) was issued as a full International Standard edition on 2025-12-19. It is designed for every industrial layer, from sensors and controllers to MES and ERP.

### Q3. How do OPC UA and MQTT differ?

**OPC UA is strong at "what" (the meaning of data); MQTT is strong at "how to send it lightly" (transport).** The MQTT 5.0 standard defines MQTT as a client-server publish/subscribe messaging transport protocol that is lightweight, open, simple and easy to implement, and suited to M2M and IoT contexts where code footprint or network bandwidth is limited. OPC UA also supports publish/subscribe (PubSub) in addition to client-server. If standardizing the names, units and structure of machine values matters most, look at OPC UA information models first; if collecting values lightly from many devices matters most, look at MQTT first.

### Q4. Can we get data from 20-year-old machines?

**In most cases, yes, but first check which communication ports they have.** The same review explains that older machines still widely use serial communication such as RS-422/RS-485, Modbus and PROFIBUS, which is not compatible with IoT protocols, so demand for adapters and gateways is high. Modbus (39%) was the most common existing protocol in the retrofit studies, and gateways handled connection, protocol conversion and sometimes edge processing. If a machine has no communication port at all, you can add sensors for only the values that matter for quality, such as temperature and pressure. Only 12% of the reviewed studies addressed secure communication, so the more you connect, the more you need to look after access rights and encryption.

### Q5. How do we connect PLC data to both MES and AI?

**A "collect once, distribute to many" structure works best.** The ISA-95 standard divides factory systems into business (Level 4, ERP), manufacturing operations (Level 3, MES) and monitoring and control (Level 2 and below). If MES and AI each pull machine data separately, the same value tends to pile up under different names and units. Settle names, units and time references once at the collection point, then distribute. Korea's Ministry of SMEs and Startups also said in its October 2026 strategy for spreading physical AI in SME manufacturing that it would improve interoperability between different equipment and systems by standardizing manufacturing data and structuring the relationships between data.

### Q6. In what order should we start?

1. Pick one quality or process problem to collect data for.
2. List each machine's age, controller, communication ports (Ethernet, serial, none), and the values you can see today.
3. Select only the values you need, with names, units, and sampling rates.
4. Choose a connection method per machine: direct PLC, gateway, or added sensor.
5. Synchronize machine clocks and decide how to link data to lot or part numbers.
6. Start with read-only connections, check access and encryption, then expand.

Decide on edge computing last. NIST's Fog Computing Conceptual Model (SP 500-325, 2018) describes decentralizing analytics and management into the network when cloud-only IoT struggles with scale, heterogeneity, and latency.

The original Korean post: https://blog.naver.com/sangza40/224515937110

## Sources
- Alqoud, Schaefer, Milisavljevic-Syed, "Industry 4.0: a systematic review of legacy manufacturing system digital retrofitting," *Manufacturing Review* 9, 32 (2022), open access: https://mfr.edp-open.org/articles/mfreview/full_html/2022/01/mfreview220051/mfreview220051.html
- OPC Foundation, "Unified Architecture": https://opcfoundation.org/about/opc-technologies/opc-ua/
- IEC, "IEC 62541-1:2025 OPC unified architecture - Part 1: Overview and concepts" (2025-12-19): https://webstore.iec.ch/en/publication/81513
- OASIS, "MQTT Version 5.0" (2019-03-07): https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html
- NIST, "Fog Computing Conceptual Model," SP 500-325 (2018-03): https://csrc.nist.gov/pubs/sp/500/325/final
- ISA, "ISA-95 Standard": https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard
- Ministry of SMEs and Startups (Korea), SME manufacturing physical AI strategy (2026-10-29, Korean): https://www.mss.go.kr/site/smba/ex/bbs/View.do?bcIdx=1072107&cbIdx=86

*I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. Views are my own.*
