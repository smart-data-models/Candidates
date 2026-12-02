<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: RunningTrack
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Running track (era:RunningTrack's own definition, verbatim, in the source ontology): A running track means any track used for train service movements; passing loops and meeting loops on plain line or track connections only required for train operation are not published Inherits attributes from era:Track/era:InfrastructureElement/era:Feature (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'RunningTrack'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `additionalBrakingInformationDocument[uri]`: Electronic document available in two EU languages from the IM stored by the Agency providing additional information as defined in point (2) of point 4.2.2.6.2 of TSI OPE. (RINF register parameter index: 1.1.1.3.11.3)
- `atoCommunicationSystem[uri]`: Supported ATO communication systems from trackside. (RINF register parameter index: 1.1.1.3.13.3, 1.2.1.1.10.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ATO Communication System' SKOS concept scheme (http://data.europa.eu/949/concepts/ato-commsys/ATOCommSystem), 2 concepts, enumerated below from era-skos.
- `atoGradeAutomation[uri]`: ATO grade of automation installed lineside. (RINF register parameter index: 1.1.1.3.13.1, 1.2.1.1.10.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ATO Grade of Automation' SKOS concept scheme (http://data.europa.eu/949/concepts/ato-grades-automation/ATOGradeOfAutomation), 5 concepts, enumerated below from era-skos.
- `atoSystemVersion[uri]`: ATO system version according to the specification referenced in TSI CCS 2023/1695 (RINF register parameter index: 1.1.1.3.13.2, 1.2.1.1.10.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ATO System Versions' SKOS concept scheme (http://data.europa.eu/949/concepts/ato-s-versions/ATOSystemVersions), 2 concepts, enumerated below from era-skos.
- `automaticDroppingDeviceRequired[boolean]`: Indication of whether an automatic dropping device (ADD) required on the vehicle. (RINF register parameter index: 1.1.1.2.5.3)
- `bigMetalMass[boolean]`: Indication of existence of metal mass in the vicinity of the location, susceptible of perturbating the reading of balises by the on-board system. (RINF register parameter index: 1.1.1.3.2.18, 1.2.1.1.1.18)
- `cantDeficiency[integer]`: Maximum cant deficiency expressed in millimetres defined as difference between the applied cant and a higher equilibrium cant the line has been designed for. (RINF register parameter index: 1.1.1.1.4.2)
- `cantDeficiencyBasicSSP[uri]`: Essential information for railway undertakings with a worse (lower) tolerated cant deficiency than those for which the ETCS trackside provides SSP (Static Speed Profiles) in conjunction with parameter Other Cant Deficiency train categories for which the ETCS trackside is configured to provide SSP. (RINF register parameter index: 1.1.1.3.2.14, 1.2.1.1.1.14) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Cant Deficiencies - Static Speed Profile Categories (Basic and Specific, type 1)' SKOS concept scheme (http://data.europa.eu/949/concepts/cant-deficiencies/CantDeficiencies), 11 concepts, enumerated below from era-skos.
- `compatibilityProcedureDocument[uri]`: Electronic document available in two EU languages from the IM stored by the Agency with: - precise procedures for the static and dynamic route compatibility checks; Or - relevant information for carrying out the checks for specific structures. (RINF register parameter index: 1.1.1.1.2.4.4)
- `conditionsSwitchClassBSystems[uri]`: Name and/or reference of the document specifying the Special technical conditions required to switch over between ERTMS/ETCS and Class B systems. (RINF register parameter index: 1.1.1.3.8.3, 1.2.1.1.7.3)
- `conditionsSwitchTrainProtectionSystems[string]`: Conditions to switch over between different class B train protection, control and warning systems. (RINF register parameter index: 1.1.1.3.8.1.1, 1.2.1.1.7.1.1)
- `contactLineSystem[uri]`: System that is used to transmit electrical energy to road or rail vehicles.
- `contactStripMaterial[uri]`: Indication of which contact strip materials are permitted to be used on the infrastructure or with which the vehicles (of the VehicleType) may be equipped with. (RINF register parameter index: 1.1.1.2.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Contact strip materials' SKOS concept scheme (http://data.europa.eu/949/concepts/contact-strip-materials/ContactStripMaterials), 52 concepts, enumerated below from era-skos.
- `contactStripMaterialMetallicContent[integer]`: Indication of max. percentage of contact strip material Impregnated Carbon permitted to be used. (RINF register parameter index: 1.1.1.2.3.4)
- `dataRadioCompatible[uri]`: Radio requirements used for demonstrating technical compatibility data. (RINF register parameter index: 1.1.1.3.3.10, 1.2.1.1.2.10) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Radio System Compatibilities Data' SKOS concept scheme (http://data.europa.eu/949/concepts/radio-system-compatibilities-data/RadioSystemCompatibilitiesData), 37 concepts, enumerated below from era-skos.
- `demonstrationENE[string]`: Unique number for EI declarations following the same format requirements as specified for EC declarations in Annex VII of Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.2.1.2)
- `demonstrationINF[string]`: Unique number for EI declarations following the same format requirements as specified for EC declarations in Annex VII of Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.1.2, 1.2.1.0.1.2, 1.2.2.0.1.2)
- `distSignToPhaseEnd[integer]`: Distance between the signboard authorizing the driver to raise pantograph or close the circuit breaker after passing the phase separation and the end of the phase separation section. (RINF register parameter index: 1.1.1.2.4.3)
- `documentRestrictionPositionContactLineSeparation[uri]`: Name and/or reference of the document specifying the restriction(s) related to the position of Multiple Traction unit(s) to comply with contact line separation. (RINF register parameter index: 1.1.1.2.5.5)
- `documentRestrictionPowerConsumption[uri]`: Name and/or reference of the document specifying the restriction(s) related to power consumption of specific electric traction unit(s). (RINF register parameter index: 1.1.1.2.5.4)
- `eddyCurrentBraking[uri]`: Indication of limitations on the use of eddy current brakes. (RINF register parameter index: 1.1.1.1.6.2, 1.2.1.0.4.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Eddy Current Braking' SKOS concept scheme (http://data.europa.eu/949/concepts/eddy-current-braking/EddyCurrentBraking), 5 concepts, enumerated below from era-skos.
- `eddyCurrentBrakingConditionsDocument[uri]`: Electronic document available in two EU languages from the IM stored by the Agency with conditions for the use of eddy current brakes identified in 1.1.1.1.6.2. (RINF register parameter index: 1.1.1.1.6.4)
- `errorCorrectionsOnboard[uri]`: List of unacceptable errors impacting the IM network that are required to be solved in the on-board according to the TSI CCS point 7.2.10.3 specification maintenance point (ETCS, GSM-R and/or ATO). An additional parameter (era:errorCorrectionsOnboardExplanation) must document if a non-implemented CR has been accepted by the IM. (RINF register parameter index: 1.1.1.3.1.2, 1.2.1.1.1.19) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Onboard Error Corrections' SKOS concept scheme (http://data.europa.eu/949/concepts/error-corrections/OnboardErrorCorrections), 111 concepts, enumerated below from era-skos.
- `errorCorrectionsOnboardExplanation[string]`: Explanation on why a mandatory onboard CR required to be solved in the on-board (ETCS, GSM-R and/or ATO) was accepted by the IM. (RINF register parameter index: 1.1.1.3.1.2, 1.2.1.1.1.19)
- `etcs[uri]`: European Train Control System (ETCS) application level supported by the track side equipment.
- `etcsDegradedSituation[uri]`: ERTMS / ETCS application level for degraded situation related to the track side equipment. (RINF register parameter index: 1.1.1.3.10.1, 1.2.1.1.9.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Level for Degraded Situations' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-situation/ETCSSituations), 4 concepts, enumerated below from era-skos.
- `flangeLubeForbidden[boolean]`: Indication whether the use of on-board device for flange lubrication is forbidden. (RINF register parameter index: 1.1.1.1.7.1)
- `freightCorridor[uri]`: Indication whether the line is designated to a Railway Freight Corridor. (RINF register parameter index: 1.1.1.1.2.3, 1.2.1.0.2.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Freight Corridors' SKOS concept scheme (http://data.europa.eu/949/concepts/freight-corridor/FreightCorridors), 11 concepts, enumerated below from era-skos.
- `gaugingCheckLocation[string]`: Location of particular points requiring specific checks due to deviations from gauging referred to in parameter Gauging (RINF register parameter index: 1.1.1.1.3.1.2, 1.2.1.0.3.5)
- `gaugingProfile[uri]`: Gauges as defined in European standard or other local gauges, including lower or upper part. (RINF register parameter index: 1.1.1.1.3.1.1, 1.2.1.0.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Gauging Profiles' SKOS concept scheme (http://data.europa.eu/949/concepts/gaugings/GaugingProfiles), 101 concepts, enumerated below from era-skos.
- `gaugingTransversalDocument[uri]`: Electronic document available from the IM stored by the Agency with the transversal section of the particular points requiring specific checks due to deviations from gauging referred to in parameter Gauging. Where relevant, guidance for the check with the particular point may be attached to the document with the transversal section. (RINF register parameter index: 1.1.1.1.3.1.3, 1.2.1.0.3.6)
- `gprsForETCS[boolean]`: Indication if GPRS can be used for ETCS (RINF register parameter index: 1.1.1.3.3.3.2, 1.2.1.1.2.3.2)
- `gprsImplementationArea[string]`: Indication of the area in which GPRS can be used for ETCS, expressed as a list of GPRS-enabled RBCs. (RINF register parameter index: 1.1.1.3.3.3.3, 1.2.1.1.2.3.3)
- `gradientProfile[string]`: Sequence of gradient values and locations of change in gradient (RINF register parameter index: 1.1.1.1.3.6)
- `gsmRActiveMobiles[uri]`: Number of simultaneous communication session on board for ETCS level 2 required for a smooth running of the train. This relates to the radio block centre (RBC) handling of communication sessions. Not safety critical and no matter of interoperability. (RINF register parameter index: 1.1.1.3.3.2, 1.2.1.1.2.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Number of active GSM-R mobiles' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-number-active-mobiles/NumberActiveMobiles), 3 concepts, enumerated below from era-skos.
- `gsmRAdditionalInfo[uri]`: Any additional information on network characteristics or corresponding document available from the IM and stored by the Agency, e.g.; interference level, leading to the recommendation of additional on-board protection. (RINF register parameter index: 1.1.1.3.3.3.1, 1.2.1.1.2.3.1)
- `gsmRNoCoverage[boolean]`: Indication if there is no GSMR coverage (RINF register parameter index: 1.1.1.3.3.8, 1.2.1.1.2.8)
- `gsmROptionalFunctions[uri]`: Use of optional GSM-R functions which might improve operation on the line. They are for information only and not for network access criteria. (RINF register parameter index: 1.1.1.3.3.3, 1.2.1.1.2.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Optional GSM-R functions' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-optional-functions/OptionalFunctions), 17 concepts, enumerated below from era-skos.
- `gsmRVersion[uri]`: GSM-R functional requirements specification (FRS) and system requirements specification (SRS) in accordance with the specification respectively referenced in Appendix A-1, index [E] and index [F], version number or baseline installed. (RINF register parameter index: 1.1.1.3.3.1, 1.2.1.1.2.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'GSM-R Versions' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-versions/GSMRVersions), 13 concepts, enumerated below from era-skos.
- `gsmrConstraintsOperateOnlyInCircuitSwitch[string]`: These constraints, where applicable, are meant to manage the limited number of circuit-switched radio connections that can be handled simultaneously by a Radio Block Center. (RINF register parameter index: 1.2.1.1.2.12)
- `gsmrForcedDeregistrationFunctionalNumber[boolean]`: This feature will determine the applicable operational rules for drivers and signallers when dealing with cab radios registered under wrong numbers. (RINF register parameter index: 1.1.1.3.3.11, 1.2.1.1.2.11)
- `gsmrNetworkCoverage[uri]`: Name of the own GSM-R network and list of GSM-R networks which are covered by a roaming agreement (for CS services). (RINF register parameter index: 1.1.1.3.3.5, 1.2.1.1.2.5) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'GSM-R Networks' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-networks/GSMRNetworks), 40 concepts, enumerated below from era-skos.
- `hasAdditionalBrakingInformation[boolean]`: Availability by the IM of additional information as defined in point (2) of point 4.2.2.6.2 of Regulation (EU) 2023/1693 - TSI OPE (RINF register parameter index: 1.1.1.3.11.2)
- `hasBallast[boolean]`: Specifies whether track construction is with sleepers embedded in ballast or not. (RINF register parameter index: 1.1.1.1.4.4)
- `hasBridge[boolean]`: Whether or not a track is associated with a bridge.
- `hasHotAxleBoxDetector[boolean]`: Existence of trackside HABD (RINF register parameter index: 1.1.1.1.7.4)
- `hasLevelCrossings[boolean]`: Indication whether level crossings (including pedestrian track crossing) exist on the section of line. (RINF register parameter index: 1.1.1.1.7.2)
- `hasPhaseSeparation[boolean]`: Indication of existence of phase separation and required information. (RINF register parameter index: 1.1.1.2.4.1.1)
- `hasSevereWeatherConditions[boolean]`: Climatic conditions on the line are severe according to European standard. (RINF register parameter index: 1.1.1.1.2.8)
- `hasSystemSeparation[boolean]`: Indication of existence of system separation (RINF register parameter index: 1.1.1.2.4.2.1)
- `hasTSITrainDetection[boolean]`: Indication if there is any train detection system installed and fully compliant with the TSI CCS (RINF register parameter index: 1.1.1.3.4.1, 1.2.1.1.3.1)
- `highSpeedLoadModelCompliance[boolean]`: For sections of line with a maximum permitted speed of 200 km/h or more. Information regarding the procedure to be used to perform the dynamic compatibility check. (RINF register parameter index: 1.1.1.1.2.4.2)
- `instructionsSwitchRadioSystems[uri]`: Name and/or reference of the document specifying the Special instructions to switch over between different radio systems. (RINF register parameter index: 1.1.1.3.8.2.1, 1.2.1.1.7.2.1)
- `isQuietRoute[boolean]`: Belonging to a 'quieter route' in accordance with Article 5b of TSI NOI. (RINF register parameter index: 1.1.1.1.7.11)
- `legacyRadioSystem[uri]`: Indication of radio legacy systems installed. (RINF register parameter index: 1.1.1.3.6.1, 1.2.1.1.5.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Legacy Radio Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/legacy-radio-systems/LegacyRadioSystems), 133 concepts, enumerated below from era-skos.
- `lineCategory[uri]`: Classification of a line according to the TSI INF (RINF register parameter index: 1.1.1.1.2.2, 1.2.1.0.2.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Line Categories' SKOS concept scheme (http://data.europa.eu/949/concepts/line-category/LineCategories), 14 concepts, enumerated below from era-skos.
- `linesideDistanceIndication[uri]`: Indication of types of appearance of track lineside distance indications. (RINF register parameter index: 1.1.1.0.0.3)
- `localRulesOrRestrictions[boolean]`: Existence of rules and restrictions of a strictly local nature (RINF register parameter index: 1.1.1.4.1, 1.2.3.1)
- `localRulesOrRestrictionsDoc[uri]`: Electronic document available from the IM stored by the Agency providing additional information. (RINF register parameter index: 1.1.1.4.2, 1.2.3.2)
- `magneticBraking[uri]`: Indication of limitations on the use of magnetic brakes. (RINF register parameter index: 1.1.1.1.6.3, 1.2.1.0.4.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Magnetic Braking' SKOS concept scheme (http://data.europa.eu/949/concepts/magnetic-braking/MagneticBraking), 5 concepts, enumerated below from era-skos.
- `magneticBrakingConditionsDocument[uri]`: Electronic document available in two EU languages from the IM stored by the Agency with conditions for the use of magnetic brakes identified in 1.1.1.1.6.3. (RINF register parameter index: 1.1.1.1.6.5)
- `maxPermittedTrainLength[number]`: Maximum train length in meters allowed on a section of line, without special permission, for the operation of freight trains. In accordance with Regulation (EU) 2024/1679, Article 15(2)(c), this maximum length must be supported by the infrastructure manager's ability to allocate sufficient train paths for freight trains of at least 740 meters (including the locomotive or locomotives), as required for the TEN-T network.
- `maximumAltitude[number]`: Highest point of the section of line above sea level in reference to Normal Amsterdam's Peil (NAP). (RINF register parameter index: 1.1.1.1.2.7)
- `maximumBrakingDistance[integer]`: The maximum value of the braking distance [in metres] of a train shall be given for the maximum line speed. (RINF register parameter index: 1.1.1.3.11.1)
- `maximumPermittedSpeed[integer]`: Nominal maximum operational speed on the line as a result of infrastructure, energy and control, command signalling subsystem characteristics expressed in kilometres/hour. (RINF register parameter index: 1.1.1.1.2.5)
- `maximumTrainDeceleration[number]`: Limit for longitudinal track resistance given as a maximum allowed train deceleration and expressed in metres per square second. (RINF register parameter index: 1.1.1.1.6.1)
- `minimumHorizontalRadius[number]`: Radius of the smallest horizontal curve of the track in metres. (RINF register parameter index: 1.1.1.1.3.7, 1.2.2.0.3.2)
- `minimumWheelDiameter[integer]`: Maximum unguided length of fixed obtuse crossings is based on a minimum wheel diameter in service expressed in millimetres. (RINF register parameter index: 1.1.1.1.5.2)
- `nationalLoadCapability[string]`: National classification for load capability (RINF register parameter index: 1.1.1.1.2.4.1)
- `otherCantDeficiencyBasicSSP[uri]`: Essential information for drivers of trains with a worse (lower) tolerated cant deficiency than those for which the ETCS trackside provides SSP (Static Speed Profiles) in conjunction with parameter Cant Deficiency used for the basic SSP. According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.14.1, 1.2.1.1.1.14.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Cant Deficiencies - Static Speed Profile Categories (Basic and Specific, type 1)' SKOS concept scheme (http://data.europa.eu/949/concepts/cant-deficiencies/CantDeficiencies), 11 concepts, enumerated below from era-skos.
- `otherPantographHead[uri]`: Indication of pantograph heads which are allowed to be used. (RINF register parameter index: 1.1.1.2.3.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Other Pantograph Heads' SKOS concept scheme (http://data.europa.eu/949/concepts/other-pantograph-heads/OtherPantographHeads), 11 concepts, enumerated below from era-skos.
- `otherTrainProtection[uri]`: Indication of existence of other system than ETCS for degraded situation. (RINF register parameter index: 1.1.1.3.10.2, 1.2.1.1.9.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Other Protection Control and Warnings' SKOS concept scheme (http://data.europa.eu/949/concepts/other-protection-control-warning/OtherProtectionControlWarnings), 47 concepts, enumerated below from era-skos.
- `partOfTENT[uri]`: Links an element to its TEN-T network classification, which includes network level, type of traffic, and European transport corridor information.
- `permittedContactForce[string]`: Indication of contact force allowed expressed in newton. (RINF register parameter index: 1.1.1.2.5.2)
- `profileNumberSemiTrailers[uri]`: Coding for combined transport for semi-trailers (for all freight and mixed-traffic lines) in accordance with the specification referenced in Appendix A-1, index [B]. (RINF register parameter index: 1.1.1.1.3.5) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Profile Numbers for Semi-Trailers' SKOS concept scheme (http://data.europa.eu/949/concepts/profile-num-semi-trailers/ProfileNumbersSemiTrailers), 35 concepts, enumerated below from era-skos.
- `profileNumberSwapBodies[uri]`: Coding for combined transport with swap bodies (for all freight and mixed-traffic lines) in accordance with the specification referenced in Appendix A-1, index [B] (RINF register parameter index: 1.1.1.1.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Profile Numbers for Swap Bodies' SKOS concept scheme (http://data.europa.eu/949/concepts/profile-num-swap-bodies/ProfileNumbersSwapBodies), 35 concepts, enumerated below from era-skos.
- `protectionLegacySystem[uri]`: Indication of which class B system is installed. (RINF register parameter index: 1.1.1.3.5.3, 1.2.1.1.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Train Protection Legacy Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/train-protection-legacy-systems/TrainProtectionLegacySystems), 136 concepts, enumerated below from era-skos.
- `publicNetworkRoaming[boolean]`: Existence of roaming to a public network. In case of Y, provide the name of the public network(s) under parameter Details on GSM-R roaming to public networks. (RINF register parameter index: 1.1.1.3.3.6, 1.2.1.1.2.6)
- `publicNetworkRoamingDetails[string]`: If roaming to public networks is configured, please indicate to which networks, for which users and in which areas. (RINF register parameter index: 1.1.1.3.3.7, 1.2.1.1.2.7)
- `radioNetworkId[string]`: Unique identification of the GSM-R network the calling mobile station has to register with, as defined in the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.3.12, 1.2.1.1.2.13)
- `railInclination[uri]`: An angle defining the inclination of the head of a rail relative to the running surface. (RINF register parameter index: 1.1.1.1.4.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Rail Inclinations' SKOS concept scheme (http://data.europa.eu/949/concepts/rail-inclinations/RailInclinations), 22 concepts, enumerated below from era-skos.
- `redLightsRequired[boolean]`: Sections where permissive driving is possible in accordance with point 4.2.2.1.2 of TSI OPE (RINF register parameter index: 1.1.1.1.7.10)
- `safeConsistLengthInformationNecessary[uri]`: Indication whether safe consist train length information from on-board is required to access the line for safety reasons and the required safety integrity level. (RINF register parameter index: 1.1.1.3.2.11, 1.2.1.1.1.11) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Safe Consistent Length required with SIL' SKOS concept scheme (http://data.europa.eu/949/concepts/safe-consist-length/SafeConsistLengthNecessary), 3 concepts, enumerated below from era-skos.
- `specificInformation[string]`: Any relevant information from the IM relating to the line layout (RINF register parameter index: 1.1.1.1.3.5.1)
- `standardCombinedTransportContainers[uri]`: Coding for combined transport for containers (for all freight and mixed-traffic lines) in accordance with the specification referenced in Appendix A-1, index [B] (RINF register parameter index: 1.1.1.1.3.8) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Standard combined transport containers' SKOS concept scheme (http://data.europa.eu/949/concepts/standard-combined-transport-containers/StandardCombinedTransportContainers), 100 concepts, enumerated below from era-skos.
- `standardCombinedTransportRollerUnits[uri]`: Coding for combined transport for roller units (for all freight and mixed-traffic lines) in accordance with the specification referenced in Appendix A-1, index [B] (RINF register parameter index: 1.1.1.1.3.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Standard combined transport profile numbers for roller units' SKOS concept scheme (http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/StandardCombinedTransportRollerUnits), 33 concepts, enumerated below from era-skos.
- `structureCheckLocation[number]`: Localisation of structures requiring specific checks (RINF register parameter index: 1.1.1.1.2.4.3)
- `temperatureRange[uri]`: Temperature range for unrestricted access to the line. (RINF register parameter index: 1.1.1.1.2.6) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Temperature ranges' SKOS concept scheme (http://data.europa.eu/949/concepts/temperature-ranges/TemperatureRanges), 4 concepts, enumerated below from era-skos.
- `tenClassification[uri]`: Indication of the part of the trans-European network the infrastructure element belongs to. (RINF register parameter index: 1.1.1.1.2.1, 1.2.1.0.2.1, 1.2.1.0.6.3, 1.2.2.0.0.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'TEN Classifications' SKOS concept scheme (http://data.europa.eu/949/concepts/ten-classifications/TENClassifications), 6 concepts, enumerated below from era-skos.
- `trackDirection[uri]`: The normal running direction is: - the same as the direction defined by the start and end of the SoL: (N) - the opposite to the direction defined by the start and end of the SoL: (O) - both directions: (B) (RINF register parameter index: 1.1.1.0.0.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Track Running Directions' SKOS concept scheme (http://data.europa.eu/949/concepts/track-running-directions/TrackRunningDirections), 3 concepts, enumerated below from era-skos.
- `trackId[string]`: Unique track identification or unique track number within operational point or section of line (RINF register parameter index: 1.1.1.0.0.1, 1.2.1.0.0.2)
- `trackLoadCapability[object]`: Relates the track with the class LoadCapability. A combination of the line category and speed at the weakest point of the track. (RINF register parameter index: 1.1.1.1.2.4) Embeds era:LoadCapability (source 'stub' value class, not separately identified).
  - `loadCapabilityLineCategory[uri]`: Part of the load capability of a track that corresponds to the line category of the load model. The load capability is a value selected from the list of load models representing the line category which is amended by value of speed [km/h] permitted for a specific load model. The list of values may also be Route Availability which is amended by value of speed [miles/h] permitted for a specific load model. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
  - `loadCapabilitySpeed[integer]`: Part of the load capability of a track that corresponds to the speed of the load model
- `trackPhaseInfo[object]`: Relates the Track with PhaseInfo. Indication of required several information on phase separation. (RINF register parameter index: 1.1.1.2.4.1.2) Embeds era:PhaseInfo (source 'stub' value class, not separately identified).
  - `phaseInfoDistanceType[string]`: Part of the phase info of a track that corresponds to the single selection of 'MIN=minimum' or 'MAX=maximum' to show whether the length is a minimum distance between the inner contact strips of the pantographs or a maximum distance between the outer contact strips of the pantographs. Multiple strings for this parameter are accepted.
  - `phaseInfoKm[number]`: Part of the phase info of a track that indicates the location from the start of the line where the new value is valid.
  - `phaseInfoLength[integer]`: Part of the phase info of a track that corresponds to the length of the phase separation in metres.
  - `phaseInfoPantographLowered[boolean]`: Part of the phase info of a track that shows whether a pantograph has to be lowered.
  - `phaseInfoSwitchOffBreaker[boolean]`: Part of the phase info of a track that shows whether the breaker has to be switched off.
- `trackRaisedPantographsDistanceAndSpeed[object]`: Indication of maximum number of raised pantographs per train allowed and minimum spacing centre line to centre line of adjacent pantograph heads, expressed in metres, at the given speed. (RINF register parameter index: 1.1.1.2.3.3) Embeds era:RaisedPantographsDistanceAndSpeed (source 'stub' value class, not separately identified).
  - `raisedPantographsDistance[integer]`: Part of the raised pantographs distance and speed of a track that corresponds to the minimum distance between pantographs, in metres.
  - `raisedPantographsNumber[integer]`: Part of the raised pantographs distance and speed of a track that corresponds to the number of pantographs.
  - `raisedPantographsSpeed[integer]`: Indication of maximum number of raised pantographs per train allowed and minimum spacing centre line to centre line of adjacent pantograph heads, expressed in metres, at the given speed.
- `trackSystemSeparationInfo[object]`: Indication of required several information on system separation (RINF register parameter index: 1.1.1.2.4.2.2) Embeds era:SystemSeparationInfo (source 'stub' value class, not separately identified).
  - `systemSeparationInfoKm[number]`: Part of the system separation info of a track. Indicates the location from the start of the line where the new value is valid. The system separation info is the Indication of required several information on system separation.
  - `systemSeparationInfoLength[integer]`: Part of the system separation info of a track that shows the length of the system separation in metres. The system separation info is the Indication of required several information on system separation.
  - `systemSeparationInfoPantographLowered[boolean]`: Part of the system separation info of a track that shows whether the pantograph has to be lowered. The system separation info is the Indication of required several information on system separation.
  - `systemSeparationInfoSwitchOffBreaker[boolean]`: Part of the system separation info of a track that shows whether the breaker has to be switched off. The system separation info is the Indication of required several information on system separation.
- `tracksideHabd[uri]`: Link between the running track and the HABD, covering the RINF parameters 1.1.1.1.7.(5-9)
- `trainDetectionSystem[uri]`: Technical characteristics of the train detection systems installed in the section of line.
- `tsiMagneticFields[boolean]`: Indication whether rules exist and are compliant with the TSI. (RINF register parameter index: 1.1.1.3.9.1, 1.2.1.1.8.1)
- `tsiPantographHead[uri]`: Indication of TSI compliant pantograph heads which are allowed to be used. (RINF register parameter index: 1.1.1.2.3.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'CompliantPantograph Heads' SKOS concept scheme (http://data.europa.eu/949/concepts/compliant-pantograph-heads/CompliantPantographHeads), 6 concepts, enumerated below from era-skos.
- `tsiSwitchCrossing[boolean]`: Switches and crossings are maintained to in service limit dimension as specified in TSI. (RINF register parameter index: 1.1.1.1.5.1)
- `tsiTractionHarmonics[boolean]`: Indication whether rules exist and are compliant with the TSI. (RINF register parameter index: 1.1.1.3.9.2, 1.2.1.1.8.2)
- `usesGroup555[boolean]`: Indication if group 555 is used trackside or whether onboard has Voice SIM Card support for Group ID 555. (RINF register parameter index: 1.1.1.3.3.4, 1.2.1.1.2.4)
- `vehicleTypesCompatibleTrafficLoad[array]`: The infrastructure managers shall provide through RINF the information to the RU regarding list of vehicle types compatible with the route for which they have already verified compatibility for parameter Traffic load and load carrying capacity of infrastructure and train detection systems, where such information is available. (RINF register parameter index: 1.1.1.5.1) Target type (VehicleType) is not published as its own SDM model in this RINF pass.
- `vehiclesCompatibleTrafficLoad[array]`: The infrastructure managers shall provide through RINF the information or a document to the RU regarding list of vehicles compatible with the route for which they have already verified compatibility for parameter Traffic load and load carrying capacity of infrastructure and train detection systems, where such information is available. (RINF register parameter index: 1.1.1.5.2) Target type (Vehicle) is not published as its own SDM model in this RINF pass.
- `verificationCCS[string]`: Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.3.1.1)
- `verificationENE[string]`: Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.2.1.1)
- `verificationINF[string]`: Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.1.1, 1.2.1.0.1.1, 1.2.2.0.1.1)
- `voiceRadioCompatible[uri]`: Radio requirements used for demonstrating technical compatibility voice. (RINF register parameter index: 1.1.1.3.3.9, 1.2.1.1.2.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Radio System Compatibilities Voice' SKOS concept scheme (http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/RadioSystemCompatibilitiesVoice), 17 concepts, enumerated below from era-skos.
- `wheelSetGauge[uri]`: A single value expressed in millimetres that identifies the track gauge. (RINF register parameter index: 1.1.1.1.4.1, 1.2.1.0.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Nominal Track Gauges' SKOS concept scheme (http://data.europa.eu/949/concepts/nominal-track-gauges/NominalTrackGauges), 8 concepts, enumerated below from era-skos.
- `accelerationLevelCrossing[uri]`: Existence of limit for acceleration of train if stopping or recovering speed close to a level crossing expressed in a specific reference acceleration curve. (RINF register parameter index: 1.1.1.1.7.3)
- `connectedTo[uri]`: Represents a bidirectional connection between two Track instances. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)
- `etcsNationalPacket44Function[uri]`: Indication whether data for national applications is transmitted between track and train. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS national packet 44 application function' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/ETCSNationalPacket44Functions), 33 concepts, enumerated below from era-skos.
- `etcsRestrictionsConditionsDoc[uri]`: Indication of the document where restrictions or conditions due to partial compliance with the TSI CCS are described.
- `switchProtectControlWarning[boolean]`: Indication whether a switch over between different systems whilst running exists. (RINF register parameter index: 1.1.1.3.8.1, 1.2.1.1.7.1)
- `switchRadioSystem[boolean]`: Indication whether a switch over between different radio systems and no communication system whilst running exists. (RINF register parameter index: 1.1.1.3.8.2, 1.2.1.1.7.2)
- `belongsTo[uri]`: Indicates that an infrastructure element belongs to a certain subset that contains common characteristics. Target type (CommonCharacteristicsSubset) is not published as its own SDM model in this RINF pass.
- `canonicalURI[string]`: The canonical URI is defined for each instance of an Infrastructure element, e.g. section of line, operational point, track, tunnel, siding. Objects of the infrastructure generated through RML mappings include (when provided) their validity start and end dates. With its identifier, plus all identifiers of its parent elements, and its validity dates, a hash URI is generated. The canonical URI is the element's URI with its identifiers and without the validity dates. All of the hash URIs of an element point to its canonical URI. Additionally, SoLs point to the canonical URIs of their start OP and end OP.
- `exemptSpecialVehiclesFromATO[boolean]`: Indicates whether special vehicles are exempted from the need to install ATO (Automatic Train Operation) for this infrastructure element.
- `exemptSpecialVehiclesFromETCS[boolean]`: Indicates whether special vehicles are exempted from the need to install ETCS (European Train Control System) for this infrastructure element.
- `exemptSpecialVehiclesFromRMR[boolean]`: Indicates whether special vehicles are exempted from the need to install RMR (Railway Mobile Radio) for this infrastructure element.
- `hasPart[array]`: Indicates that an infrastructure element is composed of one or more other (distinct) infrastructure elements. This property is used to represent part-whole relationships between infrastructure elements. An element cannot be a part of itself.
- `hashSource[string]`: This property indicates for each infrastructure element, the source, i.e. the identifier or key that was input to the hash function in order to generate the hash value that is part of the hash URI.
- `inCountry[uri]`: Indicates the country in which an entity resides. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `infrastructureManager[uri]`: Relates a subset with common characteristics with its IM, represented by an instance of organisation role that points to the infrastructure manager concept in the taxonomy.
- `isPartOf[array]`: Indicates that an infrastructure element is a part of another (distinct) infrastructure element. An element cannot be part of itself. This property is the inverse of era:hasPart and represents the partial or whole-part relationship between infrastructure elements.
- `netReference[uri]`: The reference that a physical infrastructure element has it on the topology. It may be used to define the positioning or a representation as a point, line or area
- `operatingLanguage[uri]`: The language or languages used in daily operation by infrastructure manager and published in its Network Statement, for the communication of operational or safety related messages between the staff of the infrastructure manager and the railway undertaking. (RINF register parameter index: 1.1.0.0.1.2, 1.2.0.0.0.8) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Language' SKOS concept scheme (http://publications.europa.eu/resource/authority/language), 26 concepts, enumerated below from era-skos.
- `parameterApplicability[uri]`: Relates an infrastructure element or a common characteristics subset with the applicability of a certain parameter. Target type (ParameterApplicability) is not published as its own SDM model in this RINF pass.
- `primaryLocation[uri]`: Primary location code developed for information exchange in accordance with the TSIs relating to the telematics applications subsystem. (RINF register parameter index: 1.2.0.0.0.3)
- `validity[uri]`: Relates a feature with a temporal feature to indicate a validity period. Target type (TemporalFeature) is not published as its own SDM model in this RINF pass.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `type`
<!-- /35-RequiredProperties -->

<!-- 40-NotesYaml -->
<!-- /40-NotesYaml -->

<!-- 50-DataModelHeader -->
## Data Model description of properties

Sorted alphabetically (click for details)
<!-- /50-DataModelHeader -->

<!-- 60-ModelYaml -->
<details><summary><strong>full yaml details</strong></summary>

```yaml
RunningTrack:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - RunningTrack
      description: NGSI-LD Entity type. It must be equal to 'RunningTrack'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    source:
      type: string
      description: A sequence of characters giving the source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    additionalBrakingInformationDocument:
      type: string
      format: uri
      description: 'Electronic document available in two EU languages from the IM stored by the Agency providing additional information as defined in point (2) of point 4.2.2.6.2 of TSI OPE. (RINF register parameter index: 1.1.1.3.11.3)'
      x-ngsi:
        type: Relationship
    atoCommunicationSystem:
      type: string
      format: uri
      description: 'Supported ATO communication systems from trackside. (RINF register parameter index: 1.1.1.3.13.3, 1.2.1.1.10.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ATO Communication System'' SKOS concept scheme (http://data.europa.eu/949/concepts/ato-commsys/ATOCommSystem), 2 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/ato-commsys/gsmr
      - http://data.europa.eu/949/concepts/ato-commsys/public
    atoGradeAutomation:
      type: string
      format: uri
      description: 'ATO grade of automation installed lineside. (RINF register parameter index: 1.1.1.3.13.1, 1.2.1.1.10.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ATO Grade of Automation'' SKOS concept scheme (http://data.europa.eu/949/concepts/ato-grades-automation/ATOGradeOfAutomation), 5 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/ato-grades-automation/0
      - http://data.europa.eu/949/concepts/ato-grades-automation/1
      - http://data.europa.eu/949/concepts/ato-grades-automation/2
      - http://data.europa.eu/949/concepts/ato-grades-automation/3
      - http://data.europa.eu/949/concepts/ato-grades-automation/4
    atoSystemVersion:
      type: string
      format: uri
      description: 'ATO system version according to the specification referenced in TSI CCS 2023/1695 (RINF register parameter index: 1.1.1.3.13.2, 1.2.1.1.10.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ATO System Versions'' SKOS concept scheme (http://data.europa.eu/949/concepts/ato-s-versions/ATOSystemVersions), 2 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/ato-s-versions/0
      - http://data.europa.eu/949/concepts/ato-s-versions/1
    automaticDroppingDeviceRequired:
      type: boolean
      description: 'Indication of whether an automatic dropping device (ADD) required on the vehicle. (RINF register parameter index: 1.1.1.2.5.3)'
      x-ngsi:
        type: Property
    bigMetalMass:
      type: boolean
      description: 'Indication of existence of metal mass in the vicinity of the location, susceptible of perturbating the reading of balises by the on-board system. (RINF register parameter index: 1.1.1.3.2.18, 1.2.1.1.1.18)'
      x-ngsi:
        type: Property
    cantDeficiency:
      type: integer
      description: 'Maximum cant deficiency expressed in millimetres defined as difference between the applied cant and a higher equilibrium cant the line has been designed for. (RINF register parameter index: 1.1.1.1.4.2)'
      x-ngsi:
        type: Property
    cantDeficiencyBasicSSP:
      type: string
      format: uri
      description: 'Essential information for railway undertakings with a worse (lower) tolerated cant deficiency than those for which the ETCS trackside provides SSP (Static Speed Profiles) in conjunction with parameter Other Cant Deficiency train categories for which the ETCS trackside is configured to provide SSP. (RINF register parameter index: 1.1.1.3.2.14, 1.2.1.1.1.14) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Cant Deficiencies - Static Speed Profile Categories (Basic and Specific, type 1)'' SKOS concept scheme (http://data.europa.eu/949/concepts/cant-deficiencies/CantDeficiencies), 11 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/cant-deficiencies/100
      - http://data.europa.eu/949/concepts/cant-deficiencies/130
      - http://data.europa.eu/949/concepts/cant-deficiencies/150
      - http://data.europa.eu/949/concepts/cant-deficiencies/165
      - http://data.europa.eu/949/concepts/cant-deficiencies/180
      - http://data.europa.eu/949/concepts/cant-deficiencies/210
      - http://data.europa.eu/949/concepts/cant-deficiencies/225
      - http://data.europa.eu/949/concepts/cant-deficiencies/245
      - http://data.europa.eu/949/concepts/cant-deficiencies/275
      - http://data.europa.eu/949/concepts/cant-deficiencies/300
      - http://data.europa.eu/949/concepts/cant-deficiencies/80
    compatibilityProcedureDocument:
      type: string
      format: uri
      description: "Electronic document available in two EU languages from the IM stored by the Agency with:  \n- precise procedures for the static and dynamic route compatibility checks;\nOr\n- relevant information for carrying out the checks for specific structures. (RINF register parameter index: 1.1.1.1.2.4.4)"
      x-ngsi:
        type: Relationship
    conditionsSwitchClassBSystems:
      type: string
      format: uri
      description: 'Name and/or reference of the document specifying the Special technical conditions required to switch over between ERTMS/ETCS and Class B systems. (RINF register parameter index: 1.1.1.3.8.3, 1.2.1.1.7.3)'
      x-ngsi:
        type: Relationship
    conditionsSwitchTrainProtectionSystems:
      type: string
      description: 'Conditions to switch over between different class B train protection, control and warning systems. (RINF register parameter index: 1.1.1.3.8.1.1, 1.2.1.1.7.1.1)'
      x-ngsi:
        type: Property
    contactLineSystem:
      type: string
      format: uri
      description: System that is used to transmit electrical energy to road or rail vehicles.
      x-ngsi:
        type: Relationship
    contactStripMaterial:
      type: string
      format: uri
      description: 'Indication of which contact strip materials are permitted to be used on the infrastructure or with which the vehicles (of the VehicleType) may be equipped with. (RINF register parameter index: 1.1.1.2.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Contact strip materials'' SKOS concept scheme (http://data.europa.eu/949/concepts/contact-strip-materials/ContactStripMaterials), 52 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/contact-strip-materials/10
      - http://data.europa.eu/949/concepts/contact-strip-materials/20
      - http://data.europa.eu/949/concepts/contact-strip-materials/30
      - http://data.europa.eu/949/concepts/contact-strip-materials/40
      - http://data.europa.eu/949/concepts/contact-strip-materials/50
      - http://data.europa.eu/949/concepts/contact-strip-materials/60
      - http://data.europa.eu/949/concepts/contact-strip-materials/70
      - http://data.europa.eu/949/concepts/contact-strip-materials/80
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/1950-mm-sk-carbon-with-additive-material-1450-mm-it-si-carbon-with-additive-material-and-coated-with-copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/1950-mm-sk-carbon-with-additive-material-1450-mm-si-carbon-with-additive-material-and-coated-with-copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/and-coated-with-copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-and-copper-kasperowsy-type
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-and-steel
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-bh424c
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-loaded-copper-called-high-intensity
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-sk-85-cu
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-steel-grease
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-additive-material
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-additive-material-and-coated-with-copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-additive-material-sk01acu
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-cladded-copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-cladded-copper-kasperowski-type-
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-cladded-copper-steel-winter
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-copper-inserts
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-metal
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbone-con-inserti-in-rame
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/composite-carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/copper-and-steel
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/copper-steel
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/copper-the-locomotive-shall-be-equipped-with-carbon-contact-strips-before-13-06-2021
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/copper-with-additive-material
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/en-gjl-200
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/gemetalliseerd-kool
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/graphite
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/graphite-carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/if-permitted-by-rinf-impregnated-carbon-with-cladded-copper-are-allowed
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/impregnated-carbon-with-additive-material
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/metalized-carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/metallised-carbon-sk85-cu
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/metallized-carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/mixed-material-kasperosky-type-
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/n-a-shoegear
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/n-a-third-rail-shoegear
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/none
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/not-applicable
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/plain-carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/rh85m6
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/sk85acu
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/spheroidal-graphite-cast-iron
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/steel-winter-
    contactStripMaterialMetallicContent:
      type: integer
      description: 'Indication of max. percentage of contact strip material Impregnated Carbon permitted to be used. (RINF register parameter index: 1.1.1.2.3.4)'
      x-ngsi:
        type: Property
    dataRadioCompatible:
      type: string
      format: uri
      description: 'Radio requirements used for demonstrating technical compatibility data. (RINF register parameter index: 1.1.1.3.3.10, 1.2.1.1.2.10) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Radio System Compatibilities Data'' SKOS concept scheme (http://data.europa.eu/949/concepts/radio-system-compatibilities-data/RadioSystemCompatibilitiesData), 37 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/10
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/100
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/110
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/111
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/112
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/113
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/114
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/115
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/160
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/20
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/50
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/501
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/502
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/503
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/504
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/505
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/506
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/507
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/508
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/509
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/510
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/511
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/512
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/513
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/514
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/515
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/516
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/60
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/61
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/62
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/63
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/64
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/70
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/80
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/90
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/eratv/RSC-NP-CCS7-4a
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-data/eratv/not-applicable
    demonstrationENE:
      type: string
      description: 'Unique number for EI declarations following the same format requirements as specified for EC declarations in Annex VII of Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.2.1.2)'
      x-ngsi:
        type: Property
    demonstrationINF:
      type: string
      description: 'Unique number for EI declarations following the same format requirements as specified for EC declarations in Annex VII of Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.1.2, 1.2.1.0.1.2, 1.2.2.0.1.2)'
      x-ngsi:
        type: Property
    distSignToPhaseEnd:
      type: integer
      description: 'Distance between the signboard authorizing the driver to  raise pantograph  or  close the circuit breaker  after passing the phase separation and the end of the phase separation section. (RINF register parameter index: 1.1.1.2.4.3)'
      x-ngsi:
        type: Property
    documentRestrictionPositionContactLineSeparation:
      type: string
      format: uri
      description: 'Name and/or reference of the document specifying the restriction(s) related to the position of Multiple Traction unit(s) to comply with contact line separation. (RINF register parameter index: 1.1.1.2.5.5)'
      x-ngsi:
        type: Relationship
    documentRestrictionPowerConsumption:
      type: string
      format: uri
      description: 'Name and/or reference of the document specifying the restriction(s) related to power consumption of specific electric traction unit(s). (RINF register parameter index: 1.1.1.2.5.4)'
      x-ngsi:
        type: Relationship
    eddyCurrentBraking:
      type: string
      format: uri
      description: 'Indication of limitations on the use of eddy current brakes. (RINF register parameter index: 1.1.1.1.6.2, 1.2.1.0.4.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Eddy Current Braking'' SKOS concept scheme (http://data.europa.eu/949/concepts/eddy-current-braking/EddyCurrentBraking), 5 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/eddy-current-braking/10
      - http://data.europa.eu/949/concepts/eddy-current-braking/20
      - http://data.europa.eu/949/concepts/eddy-current-braking/30
      - http://data.europa.eu/949/concepts/eddy-current-braking/40
      - http://data.europa.eu/949/concepts/eddy-current-braking/50
    eddyCurrentBrakingConditionsDocument:
      type: string
      format: uri
      description: 'Electronic document available in two EU languages from the IM stored by the Agency with conditions for the use of eddy current brakes identified in 1.1.1.1.6.2. (RINF register parameter index: 1.1.1.1.6.4)'
      x-ngsi:
        type: Relationship
    errorCorrectionsOnboard:
      type: string
      format: uri
      description: 'List of unacceptable errors impacting the IM network that are required to be solved in the on-board according to the TSI CCS point 7.2.10.3 specification maintenance point (ETCS, GSM-R and/or ATO). An additional parameter (era:errorCorrectionsOnboardExplanation) must document if a non-implemented CR has been accepted by the IM. (RINF register parameter index: 1.1.1.3.1.2, 1.2.1.1.1.19) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Onboard Error Corrections'' SKOS concept scheme (http://data.europa.eu/949/concepts/error-corrections/OnboardErrorCorrections), 111 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/error-corrections/1021
      - http://data.europa.eu/949/concepts/error-corrections/1023
      - http://data.europa.eu/949/concepts/error-corrections/1028
      - http://data.europa.eu/949/concepts/error-corrections/1120
      - http://data.europa.eu/949/concepts/error-corrections/1128
      - http://data.europa.eu/949/concepts/error-corrections/1130
      - http://data.europa.eu/949/concepts/error-corrections/1146
      - http://data.europa.eu/949/concepts/error-corrections/1162
      - http://data.europa.eu/949/concepts/error-corrections/1166
      - http://data.europa.eu/949/concepts/error-corrections/1170
      - http://data.europa.eu/949/concepts/error-corrections/1171
      - http://data.europa.eu/949/concepts/error-corrections/1240
      - http://data.europa.eu/949/concepts/error-corrections/1251
      - http://data.europa.eu/949/concepts/error-corrections/1252
      - http://data.europa.eu/949/concepts/error-corrections/1259
      - http://data.europa.eu/949/concepts/error-corrections/1263
      - http://data.europa.eu/949/concepts/error-corrections/1264
      - http://data.europa.eu/949/concepts/error-corrections/1267
      - http://data.europa.eu/949/concepts/error-corrections/1274
      - http://data.europa.eu/949/concepts/error-corrections/1282
      - http://data.europa.eu/949/concepts/error-corrections/1288
      - http://data.europa.eu/949/concepts/error-corrections/1290
      - http://data.europa.eu/949/concepts/error-corrections/1292
      - http://data.europa.eu/949/concepts/error-corrections/1293
      - http://data.europa.eu/949/concepts/error-corrections/1295
      - http://data.europa.eu/949/concepts/error-corrections/1296
      - http://data.europa.eu/949/concepts/error-corrections/1300
      - http://data.europa.eu/949/concepts/error-corrections/1304
      - http://data.europa.eu/949/concepts/error-corrections/1306
      - http://data.europa.eu/949/concepts/error-corrections/1307
      - http://data.europa.eu/949/concepts/error-corrections/1309
      - http://data.europa.eu/949/concepts/error-corrections/1310
      - http://data.europa.eu/949/concepts/error-corrections/1311
      - http://data.europa.eu/949/concepts/error-corrections/1312
      - http://data.europa.eu/949/concepts/error-corrections/1313
      - http://data.europa.eu/949/concepts/error-corrections/1317
      - http://data.europa.eu/949/concepts/error-corrections/1318
      - http://data.europa.eu/949/concepts/error-corrections/1319
      - http://data.europa.eu/949/concepts/error-corrections/1320
      - http://data.europa.eu/949/concepts/error-corrections/1321
      - http://data.europa.eu/949/concepts/error-corrections/1322
      - http://data.europa.eu/949/concepts/error-corrections/1324
      - http://data.europa.eu/949/concepts/error-corrections/1325
      - http://data.europa.eu/949/concepts/error-corrections/1326
      - http://data.europa.eu/949/concepts/error-corrections/1327
      - http://data.europa.eu/949/concepts/error-corrections/1328
      - http://data.europa.eu/949/concepts/error-corrections/1329
      - http://data.europa.eu/949/concepts/error-corrections/1330
      - http://data.europa.eu/949/concepts/error-corrections/1331
      - http://data.europa.eu/949/concepts/error-corrections/1332
      - http://data.europa.eu/949/concepts/error-corrections/1333
      - http://data.europa.eu/949/concepts/error-corrections/1334
      - http://data.europa.eu/949/concepts/error-corrections/1335
      - http://data.europa.eu/949/concepts/error-corrections/1338
      - http://data.europa.eu/949/concepts/error-corrections/1340
      - http://data.europa.eu/949/concepts/error-corrections/1341
      - http://data.europa.eu/949/concepts/error-corrections/1342
      - http://data.europa.eu/949/concepts/error-corrections/1345
      - http://data.europa.eu/949/concepts/error-corrections/1347
      - http://data.europa.eu/949/concepts/error-corrections/1348
      - http://data.europa.eu/949/concepts/error-corrections/1349
      - http://data.europa.eu/949/concepts/error-corrections/1353
      - http://data.europa.eu/949/concepts/error-corrections/1354
      - http://data.europa.eu/949/concepts/error-corrections/1358
      - http://data.europa.eu/949/concepts/error-corrections/1370
      - http://data.europa.eu/949/concepts/error-corrections/1371
      - http://data.europa.eu/949/concepts/error-corrections/1372
      - http://data.europa.eu/949/concepts/error-corrections/1376
      - http://data.europa.eu/949/concepts/error-corrections/1377
      - http://data.europa.eu/949/concepts/error-corrections/1382
      - http://data.europa.eu/949/concepts/error-corrections/1383
      - http://data.europa.eu/949/concepts/error-corrections/1384
      - http://data.europa.eu/949/concepts/error-corrections/1386
      - http://data.europa.eu/949/concepts/error-corrections/1387
      - http://data.europa.eu/949/concepts/error-corrections/1389
      - http://data.europa.eu/949/concepts/error-corrections/1395
      - http://data.europa.eu/949/concepts/error-corrections/1396
      - http://data.europa.eu/949/concepts/error-corrections/1397
      - http://data.europa.eu/949/concepts/error-corrections/1398
      - http://data.europa.eu/949/concepts/error-corrections/1405
      - http://data.europa.eu/949/concepts/error-corrections/1406
      - http://data.europa.eu/949/concepts/error-corrections/1408
      - http://data.europa.eu/949/concepts/error-corrections/1409
      - http://data.europa.eu/949/concepts/error-corrections/1410
      - http://data.europa.eu/949/concepts/error-corrections/1411
      - http://data.europa.eu/949/concepts/error-corrections/1413
      - http://data.europa.eu/949/concepts/error-corrections/1414
      - http://data.europa.eu/949/concepts/error-corrections/1415
      - http://data.europa.eu/949/concepts/error-corrections/1417
      - http://data.europa.eu/949/concepts/error-corrections/1418
      - http://data.europa.eu/949/concepts/error-corrections/1419
      - http://data.europa.eu/949/concepts/error-corrections/1423
      - http://data.europa.eu/949/concepts/error-corrections/1427
      - http://data.europa.eu/949/concepts/error-corrections/1428
      - http://data.europa.eu/949/concepts/error-corrections/1429
      - http://data.europa.eu/949/concepts/error-corrections/1431
      - http://data.europa.eu/949/concepts/error-corrections/1432
      - http://data.europa.eu/949/concepts/error-corrections/5036
      - http://data.europa.eu/949/concepts/error-corrections/5037
      - http://data.europa.eu/949/concepts/error-corrections/5038
      - http://data.europa.eu/949/concepts/error-corrections/5039
      - http://data.europa.eu/949/concepts/error-corrections/5040
      - http://data.europa.eu/949/concepts/error-corrections/5041
      - http://data.europa.eu/949/concepts/error-corrections/5042
      - http://data.europa.eu/949/concepts/error-corrections/5049
      - http://data.europa.eu/949/concepts/error-corrections/5050
      - http://data.europa.eu/949/concepts/error-corrections/5054
      - http://data.europa.eu/949/concepts/error-corrections/5057
      - http://data.europa.eu/949/concepts/error-corrections/887
      - http://data.europa.eu/949/concepts/error-corrections/940
      - http://data.europa.eu/949/concepts/error-corrections/994
    errorCorrectionsOnboardExplanation:
      type: string
      description: 'Explanation on why a mandatory onboard CR required to be solved in the on-board (ETCS, GSM-R and/or ATO) was accepted by the IM. (RINF register parameter index: 1.1.1.3.1.2, 1.2.1.1.1.19)'
      x-ngsi:
        type: Property
    etcs:
      type: string
      format: uri
      description: European Train Control System (ETCS) application level supported by the track side equipment.
      x-ngsi:
        type: Relationship
    etcsDegradedSituation:
      type: string
      format: uri
      description: 'ERTMS / ETCS application level for degraded situation related to the track side equipment. (RINF register parameter index: 1.1.1.3.10.1, 1.2.1.1.9.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS Level for Degraded Situations'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-situation/ETCSSituations), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-situation/10
      - http://data.europa.eu/949/concepts/etcs-situation/11
      - http://data.europa.eu/949/concepts/etcs-situation/20
      - http://data.europa.eu/949/concepts/etcs-situation/50
    flangeLubeForbidden:
      type: boolean
      description: 'Indication whether the use of on-board device for flange lubrication is forbidden. (RINF register parameter index: 1.1.1.1.7.1)'
      x-ngsi:
        type: Property
    freightCorridor:
      type: string
      format: uri
      description: 'Indication whether the line is designated to a Railway Freight Corridor. (RINF register parameter index: 1.1.1.1.2.3, 1.2.1.0.2.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Freight Corridors'' SKOS concept scheme (http://data.europa.eu/949/concepts/freight-corridor/FreightCorridors), 11 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/freight-corridor/10
      - http://data.europa.eu/949/concepts/freight-corridor/100
      - http://data.europa.eu/949/concepts/freight-corridor/110
      - http://data.europa.eu/949/concepts/freight-corridor/20
      - http://data.europa.eu/949/concepts/freight-corridor/30
      - http://data.europa.eu/949/concepts/freight-corridor/40
      - http://data.europa.eu/949/concepts/freight-corridor/50
      - http://data.europa.eu/949/concepts/freight-corridor/60
      - http://data.europa.eu/949/concepts/freight-corridor/70
      - http://data.europa.eu/949/concepts/freight-corridor/80
      - http://data.europa.eu/949/concepts/freight-corridor/90
    gaugingCheckLocation:
      type: string
      description: 'Location of particular points requiring specific checks due to deviations from gauging referred to in parameter Gauging (RINF register parameter index: 1.1.1.1.3.1.2, 1.2.1.0.3.5)'
      x-ngsi:
        type: Property
    gaugingProfile:
      type: string
      format: uri
      description: 'Gauges as defined in European standard or other local gauges, including lower or upper part. (RINF register parameter index: 1.1.1.1.3.1.1, 1.2.1.0.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Gauging Profiles'' SKOS concept scheme (http://data.europa.eu/949/concepts/gaugings/GaugingProfiles), 101 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/gaugings/10
      - http://data.europa.eu/949/concepts/gaugings/100
      - http://data.europa.eu/949/concepts/gaugings/110
      - http://data.europa.eu/949/concepts/gaugings/120
      - http://data.europa.eu/949/concepts/gaugings/130
      - http://data.europa.eu/949/concepts/gaugings/140
      - http://data.europa.eu/949/concepts/gaugings/150
      - http://data.europa.eu/949/concepts/gaugings/160
      - http://data.europa.eu/949/concepts/gaugings/170
      - http://data.europa.eu/949/concepts/gaugings/180
      - http://data.europa.eu/949/concepts/gaugings/190
      - http://data.europa.eu/949/concepts/gaugings/20
      - http://data.europa.eu/949/concepts/gaugings/200
      - http://data.europa.eu/949/concepts/gaugings/210
      - http://data.europa.eu/949/concepts/gaugings/220
      - http://data.europa.eu/949/concepts/gaugings/230
      - http://data.europa.eu/949/concepts/gaugings/240
      - http://data.europa.eu/949/concepts/gaugings/250
      - http://data.europa.eu/949/concepts/gaugings/260
      - http://data.europa.eu/949/concepts/gaugings/270
      - http://data.europa.eu/949/concepts/gaugings/280
      - http://data.europa.eu/949/concepts/gaugings/290
      - http://data.europa.eu/949/concepts/gaugings/30
      - http://data.europa.eu/949/concepts/gaugings/300
      - http://data.europa.eu/949/concepts/gaugings/310
      - http://data.europa.eu/949/concepts/gaugings/320
      - http://data.europa.eu/949/concepts/gaugings/330
      - http://data.europa.eu/949/concepts/gaugings/340
      - http://data.europa.eu/949/concepts/gaugings/341
      - http://data.europa.eu/949/concepts/gaugings/342
      - http://data.europa.eu/949/concepts/gaugings/350
      - http://data.europa.eu/949/concepts/gaugings/360
      - http://data.europa.eu/949/concepts/gaugings/370
      - http://data.europa.eu/949/concepts/gaugings/380
      - http://data.europa.eu/949/concepts/gaugings/389
      - http://data.europa.eu/949/concepts/gaugings/390
      - http://data.europa.eu/949/concepts/gaugings/40
      - http://data.europa.eu/949/concepts/gaugings/400
      - http://data.europa.eu/949/concepts/gaugings/410
      - http://data.europa.eu/949/concepts/gaugings/411
      - http://data.europa.eu/949/concepts/gaugings/412
      - http://data.europa.eu/949/concepts/gaugings/413
      - http://data.europa.eu/949/concepts/gaugings/414
      - http://data.europa.eu/949/concepts/gaugings/415
      - http://data.europa.eu/949/concepts/gaugings/416
      - http://data.europa.eu/949/concepts/gaugings/417
      - http://data.europa.eu/949/concepts/gaugings/418
      - http://data.europa.eu/949/concepts/gaugings/419
      - http://data.europa.eu/949/concepts/gaugings/420
      - http://data.europa.eu/949/concepts/gaugings/421
      - http://data.europa.eu/949/concepts/gaugings/422
      - http://data.europa.eu/949/concepts/gaugings/423
      - http://data.europa.eu/949/concepts/gaugings/424
      - http://data.europa.eu/949/concepts/gaugings/425
      - http://data.europa.eu/949/concepts/gaugings/426
      - http://data.europa.eu/949/concepts/gaugings/427
      - http://data.europa.eu/949/concepts/gaugings/428
      - http://data.europa.eu/949/concepts/gaugings/429
      - http://data.europa.eu/949/concepts/gaugings/430
      - http://data.europa.eu/949/concepts/gaugings/431
      - http://data.europa.eu/949/concepts/gaugings/432
      - http://data.europa.eu/949/concepts/gaugings/433
      - http://data.europa.eu/949/concepts/gaugings/434
      - http://data.europa.eu/949/concepts/gaugings/435
      - http://data.europa.eu/949/concepts/gaugings/436
      - http://data.europa.eu/949/concepts/gaugings/437
      - http://data.europa.eu/949/concepts/gaugings/438
      - http://data.europa.eu/949/concepts/gaugings/50
      - http://data.europa.eu/949/concepts/gaugings/510
      - http://data.europa.eu/949/concepts/gaugings/520
      - http://data.europa.eu/949/concepts/gaugings/530
      - http://data.europa.eu/949/concepts/gaugings/540
      - http://data.europa.eu/949/concepts/gaugings/541
      - http://data.europa.eu/949/concepts/gaugings/60
      - http://data.europa.eu/949/concepts/gaugings/70
      - http://data.europa.eu/949/concepts/gaugings/80
      - http://data.europa.eu/949/concepts/gaugings/90
      - http://data.europa.eu/949/concepts/gaugings/eratv/csn-28-0312
      - http://data.europa.eu/949/concepts/gaugings/eratv/de3-lower-parts-gi2
      - http://data.europa.eu/949/concepts/gaugings/eratv/dk1
      - http://data.europa.eu/949/concepts/gaugings/eratv/g1-gi1
      - http://data.europa.eu/949/concepts/gaugings/eratv/g1-gi2
      - http://data.europa.eu/949/concepts/gaugings/eratv/g1-gl1
      - http://data.europa.eu/949/concepts/gaugings/eratv/g1-up-and-gi2-down
      - http://data.europa.eu/949/concepts/gaugings/eratv/g1-with-gic2-upper-parts
      - http://data.europa.eu/949/concepts/gaugings/eratv/g2-gl1-with-timber-casette-20-feet
      - http://data.europa.eu/949/concepts/gaugings/eratv/galibo-renfe-01-10-86
      - http://data.europa.eu/949/concepts/gaugings/eratv/gb-gi2
      - http://data.europa.eu/949/concepts/gaugings/eratv/gb-m6
      - http://data.europa.eu/949/concepts/gaugings/eratv/gc-gl1
      - http://data.europa.eu/949/concepts/gaugings/eratv/gl1
      - http://data.europa.eu/949/concepts/gaugings/eratv/n01
      - http://data.europa.eu/949/concepts/gaugings/eratv/nl-dutch-network
      - http://data.europa.eu/949/concepts/gaugings/eratv/nntr-bek-1465-bilag-3
      - http://data.europa.eu/949/concepts/gaugings/eratv/ocf-02
      - http://data.europa.eu/949/concepts/gaugings/eratv/per-altesse-greater-3250-mm-previsto-505-1
      - http://data.europa.eu/949/concepts/gaugings/eratv/per-altesse-less-3250-mm-rispetta-uic-505-1
      - http://data.europa.eu/949/concepts/gaugings/eratv/uic-505-1
      - http://data.europa.eu/949/concepts/gaugings/eratv/uic-505-1-excluding-doorsteps
      - http://data.europa.eu/949/concepts/gaugings/eratv/w6a-uk-network
      - http://data.europa.eu/949/concepts/gaugings/eratv/w6a-upper-lower-sectors-uk-network
    gaugingTransversalDocument:
      type: string
      format: uri
      description: 'Electronic document available from the IM stored by the Agency with the transversal section of the particular points requiring specific checks due to deviations from gauging referred to in parameter Gauging. Where relevant, guidance for the check with the particular point may be attached to the document with the transversal section. (RINF register parameter index: 1.1.1.1.3.1.3, 1.2.1.0.3.6)'
      x-ngsi:
        type: Relationship
    gprsForETCS:
      type: boolean
      description: 'Indication if GPRS can be used for ETCS (RINF register parameter index: 1.1.1.3.3.3.2, 1.2.1.1.2.3.2)'
      x-ngsi:
        type: Property
    gprsImplementationArea:
      type: string
      description: 'Indication of the area in which GPRS can be used for ETCS, expressed as a list of GPRS-enabled RBCs. (RINF register parameter index: 1.1.1.3.3.3.3, 1.2.1.1.2.3.3)'
      x-ngsi:
        type: Property
    gradientProfile:
      type: string
      description: 'Sequence of gradient values and locations of change in gradient (RINF register parameter index: 1.1.1.1.3.6)'
      x-ngsi:
        type: Property
    gsmRActiveMobiles:
      type: string
      format: uri
      description: 'Number of simultaneous communication session on board for ETCS level 2 required for a smooth running of the train. This relates to the radio block centre (RBC) handling of communication sessions. Not safety critical and no matter of interoperability. (RINF register parameter index: 1.1.1.3.3.2, 1.2.1.1.2.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Number of active GSM-R mobiles'' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-number-active-mobiles/NumberActiveMobiles), 3 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/gsmr-number-active-mobiles/10
      - http://data.europa.eu/949/concepts/gsmr-number-active-mobiles/20
      - http://data.europa.eu/949/concepts/gsmr-number-active-mobiles/30
    gsmRAdditionalInfo:
      type: string
      format: uri
      description: 'Any additional information on network characteristics or corresponding document available from the IM and stored by the Agency, e.g.; interference level, leading to the recommendation of additional on-board protection. (RINF register parameter index: 1.1.1.3.3.3.1, 1.2.1.1.2.3.1)'
      x-ngsi:
        type: Relationship
    gsmRNoCoverage:
      type: boolean
      description: 'Indication if there is no GSMR coverage (RINF register parameter index: 1.1.1.3.3.8, 1.2.1.1.2.8)'
      x-ngsi:
        type: Property
    gsmROptionalFunctions:
      type: string
      format: uri
      description: 'Use of optional GSM-R functions which might improve operation on the line. They are for information only and not for network access criteria. (RINF register parameter index: 1.1.1.3.3.3, 1.2.1.1.2.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Optional GSM-R functions'' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-optional-functions/OptionalFunctions), 17 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/10
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/100
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/110
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/130
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/140
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/150
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/160
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/170
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/180
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/20
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/30
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/40
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/50
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/60
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/70
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/80
      - http://data.europa.eu/949/concepts/gsmr-optional-functions/90
    gsmRVersion:
      type: string
      format: uri
      description: 'GSM-R functional requirements specification (FRS) and system requirements specification (SRS) in accordance with the specification respectively referenced in Appendix A-1, index [E] and index [F], version number or baseline installed. (RINF register parameter index: 1.1.1.3.3.1, 1.2.1.1.2.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''GSM-R Versions'' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-versions/GSMRVersions), 13 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/gsmr-versions/00
      - http://data.europa.eu/949/concepts/gsmr-versions/50
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/6-14
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/7-15
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/7-3-0_15-3-0-Decision-2012-696-EU_Set_1
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/7-3-0_15-3-0-Decision-2012-696-EU_Set_2
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/7-4-0_15-4-0-Decision-2015-14_Set_1
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/7-4-0_15-4-0-Decision-2015-14_Set_2
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/8-0-0_16-0-0-Regulation-2016-919_Set_1
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/8-0-0_16-0-0-Regulation-2016-919_Set_2
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/8-0-0_16-0-0-Regulation-2016-919_Set_3
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/8-1-0_16-1-0
      - http://data.europa.eu/949/concepts/gsmr-versions/eratv/Implementing_Regulation_EU_2023-1695_B1MR1
    gsmrConstraintsOperateOnlyInCircuitSwitch:
      type: string
      description: 'These constraints, where applicable, are meant to manage the limited number of circuit-switched radio connections that can be handled simultaneously by a Radio Block Center. (RINF register parameter index: 1.2.1.1.2.12)'
      x-ngsi:
        type: Property
    gsmrForcedDeregistrationFunctionalNumber:
      type: boolean
      description: 'This feature will determine the applicable operational rules for drivers and signallers when dealing with cab radios registered under wrong numbers. (RINF register parameter index: 1.1.1.3.3.11, 1.2.1.1.2.11)'
      x-ngsi:
        type: Property
    gsmrNetworkCoverage:
      type: string
      format: uri
      description: 'Name of the own GSM-R network and list of GSM-R networks which are covered by a roaming agreement (for CS services). (RINF register parameter index: 1.1.1.3.3.5, 1.2.1.1.2.5) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''GSM-R Networks'' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-networks/GSMRNetworks), 40 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/gsmr-networks/10
      - http://data.europa.eu/949/concepts/gsmr-networks/100
      - http://data.europa.eu/949/concepts/gsmr-networks/110
      - http://data.europa.eu/949/concepts/gsmr-networks/120
      - http://data.europa.eu/949/concepts/gsmr-networks/130
      - http://data.europa.eu/949/concepts/gsmr-networks/140
      - http://data.europa.eu/949/concepts/gsmr-networks/150
      - http://data.europa.eu/949/concepts/gsmr-networks/160
      - http://data.europa.eu/949/concepts/gsmr-networks/170
      - http://data.europa.eu/949/concepts/gsmr-networks/180
      - http://data.europa.eu/949/concepts/gsmr-networks/190
      - http://data.europa.eu/949/concepts/gsmr-networks/20
      - http://data.europa.eu/949/concepts/gsmr-networks/200
      - http://data.europa.eu/949/concepts/gsmr-networks/210
      - http://data.europa.eu/949/concepts/gsmr-networks/220
      - http://data.europa.eu/949/concepts/gsmr-networks/230
      - http://data.europa.eu/949/concepts/gsmr-networks/240
      - http://data.europa.eu/949/concepts/gsmr-networks/250
      - http://data.europa.eu/949/concepts/gsmr-networks/260
      - http://data.europa.eu/949/concepts/gsmr-networks/270
      - http://data.europa.eu/949/concepts/gsmr-networks/280
      - http://data.europa.eu/949/concepts/gsmr-networks/290
      - http://data.europa.eu/949/concepts/gsmr-networks/30
      - http://data.europa.eu/949/concepts/gsmr-networks/300
      - http://data.europa.eu/949/concepts/gsmr-networks/310
      - http://data.europa.eu/949/concepts/gsmr-networks/320
      - http://data.europa.eu/949/concepts/gsmr-networks/330
      - http://data.europa.eu/949/concepts/gsmr-networks/340
      - http://data.europa.eu/949/concepts/gsmr-networks/350
      - http://data.europa.eu/949/concepts/gsmr-networks/360
      - http://data.europa.eu/949/concepts/gsmr-networks/370
      - http://data.europa.eu/949/concepts/gsmr-networks/380
      - http://data.europa.eu/949/concepts/gsmr-networks/390
      - http://data.europa.eu/949/concepts/gsmr-networks/40
      - http://data.europa.eu/949/concepts/gsmr-networks/400
      - http://data.europa.eu/949/concepts/gsmr-networks/50
      - http://data.europa.eu/949/concepts/gsmr-networks/60
      - http://data.europa.eu/949/concepts/gsmr-networks/70
      - http://data.europa.eu/949/concepts/gsmr-networks/80
      - http://data.europa.eu/949/concepts/gsmr-networks/90
    hasAdditionalBrakingInformation:
      type: boolean
      description: 'Availability by the IM of additional information as defined in point (2) of point 4.2.2.6.2 of Regulation (EU) 2023/1693 - TSI OPE (RINF register parameter index: 1.1.1.3.11.2)'
      x-ngsi:
        type: Property
    hasBallast:
      type: boolean
      description: 'Specifies whether track construction is with sleepers embedded in ballast or not. (RINF register parameter index: 1.1.1.1.4.4)'
      x-ngsi:
        type: Property
    hasBridge:
      type: boolean
      description: Whether or not a track is associated with a bridge.
      x-ngsi:
        type: Property
    hasHotAxleBoxDetector:
      type: boolean
      description: 'Existence of trackside HABD (RINF register parameter index: 1.1.1.1.7.4)'
      x-ngsi:
        type: Property
    hasLevelCrossings:
      type: boolean
      description: 'Indication whether level crossings (including pedestrian track crossing) exist on the section of line. (RINF register parameter index: 1.1.1.1.7.2)'
      x-ngsi:
        type: Property
    hasPhaseSeparation:
      type: boolean
      description: 'Indication of existence of phase separation and required information. (RINF register parameter index: 1.1.1.2.4.1.1)'
      x-ngsi:
        type: Property
    hasSevereWeatherConditions:
      type: boolean
      description: 'Climatic conditions on the line are severe according to European standard. (RINF register parameter index: 1.1.1.1.2.8)'
      x-ngsi:
        type: Property
    hasSystemSeparation:
      type: boolean
      description: 'Indication of existence of system separation (RINF register parameter index: 1.1.1.2.4.2.1)'
      x-ngsi:
        type: Property
    hasTSITrainDetection:
      type: boolean
      description: 'Indication if there is any train detection system installed and fully compliant with the TSI CCS (RINF register parameter index: 1.1.1.3.4.1, 1.2.1.1.3.1)'
      x-ngsi:
        type: Property
    highSpeedLoadModelCompliance:
      type: boolean
      description: 'For sections of line with a maximum permitted speed of 200 km/h or more. Information regarding the procedure to be used to perform the dynamic compatibility check. (RINF register parameter index: 1.1.1.1.2.4.2)'
      x-ngsi:
        type: Property
    instructionsSwitchRadioSystems:
      type: string
      format: uri
      description: 'Name and/or reference of the document specifying the Special instructions to switch over between different radio systems. (RINF register parameter index: 1.1.1.3.8.2.1, 1.2.1.1.7.2.1)'
      x-ngsi:
        type: Relationship
    isQuietRoute:
      type: boolean
      description: 'Belonging to a ''quieter route'' in accordance with Article 5b of TSI NOI. (RINF register parameter index: 1.1.1.1.7.11)'
      x-ngsi:
        type: Property
    legacyRadioSystem:
      type: string
      format: uri
      description: 'Indication of radio legacy systems installed. (RINF register parameter index: 1.1.1.3.6.1, 1.2.1.1.5.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Legacy Radio Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/legacy-radio-systems/LegacyRadioSystems), 133 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/101
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/102
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/103
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/104
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/105
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/106
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/107
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/108
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/109
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/110
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/111
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/112
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/113
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/114
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/115
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/116
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/117
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/118
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/119
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/120
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/121
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/122
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/123
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/124
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/125
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/26
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/27
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/28
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/29
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/30
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/31
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/32
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/33
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/34
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/35
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/36
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/37
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/38
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/39
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/40
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/41
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/42
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/43
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/44
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/45
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/46
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/47
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/48
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/49
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/50
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/51
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/52
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/53
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/54
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/55
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/56
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/57
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/58
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/59
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/60
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/61
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/62
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/63
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/64
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/65
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/66
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/67
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/68
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/69
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/70
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/71
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/72
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/73
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/74
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/75
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/76
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/77
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/78
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/79
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/80
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/81
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/82
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/83
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/84
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/85
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/86
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/87
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/88
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/89
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/90
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/91
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/92
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/93
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/94
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/95
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/96
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/97
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/98
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/99
      - http://data.europa.eu/949/concepts/legacy-radio-systems/01
      - http://data.europa.eu/949/concepts/legacy-radio-systems/02
      - http://data.europa.eu/949/concepts/legacy-radio-systems/03
      - http://data.europa.eu/949/concepts/legacy-radio-systems/04
      - http://data.europa.eu/949/concepts/legacy-radio-systems/05
      - http://data.europa.eu/949/concepts/legacy-radio-systems/06
      - http://data.europa.eu/949/concepts/legacy-radio-systems/07
      - http://data.europa.eu/949/concepts/legacy-radio-systems/08
      - http://data.europa.eu/949/concepts/legacy-radio-systems/09
      - http://data.europa.eu/949/concepts/legacy-radio-systems/10
      - http://data.europa.eu/949/concepts/legacy-radio-systems/100
      - http://data.europa.eu/949/concepts/legacy-radio-systems/11
      - http://data.europa.eu/949/concepts/legacy-radio-systems/12
      - http://data.europa.eu/949/concepts/legacy-radio-systems/13
      - http://data.europa.eu/949/concepts/legacy-radio-systems/14
      - http://data.europa.eu/949/concepts/legacy-radio-systems/15
      - http://data.europa.eu/949/concepts/legacy-radio-systems/16
      - http://data.europa.eu/949/concepts/legacy-radio-systems/17
      - http://data.europa.eu/949/concepts/legacy-radio-systems/18
      - http://data.europa.eu/949/concepts/legacy-radio-systems/19
      - http://data.europa.eu/949/concepts/legacy-radio-systems/20
      - http://data.europa.eu/949/concepts/legacy-radio-systems/21
      - http://data.europa.eu/949/concepts/legacy-radio-systems/22
      - http://data.europa.eu/949/concepts/legacy-radio-systems/23
      - http://data.europa.eu/949/concepts/legacy-radio-systems/24
      - http://data.europa.eu/949/concepts/legacy-radio-systems/25
      - http://data.europa.eu/949/concepts/legacy-radio-systems/26
      - http://data.europa.eu/949/concepts/legacy-radio-systems/27
      - http://data.europa.eu/949/concepts/legacy-radio-systems/28
      - http://data.europa.eu/949/concepts/legacy-radio-systems/29
      - http://data.europa.eu/949/concepts/legacy-radio-systems/30
      - http://data.europa.eu/949/concepts/legacy-radio-systems/31
      - http://data.europa.eu/949/concepts/legacy-radio-systems/32
      - http://data.europa.eu/949/concepts/legacy-radio-systems/33
    lineCategory:
      type: string
      format: uri
      description: 'Classification of a line according to the TSI INF (RINF register parameter index: 1.1.1.1.2.2, 1.2.1.0.2.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Line Categories'' SKOS concept scheme (http://data.europa.eu/949/concepts/line-category/LineCategories), 14 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/line-category/10
      - http://data.europa.eu/949/concepts/line-category/100
      - http://data.europa.eu/949/concepts/line-category/110
      - http://data.europa.eu/949/concepts/line-category/120
      - http://data.europa.eu/949/concepts/line-category/130
      - http://data.europa.eu/949/concepts/line-category/140
      - http://data.europa.eu/949/concepts/line-category/20
      - http://data.europa.eu/949/concepts/line-category/30
      - http://data.europa.eu/949/concepts/line-category/40
      - http://data.europa.eu/949/concepts/line-category/50
      - http://data.europa.eu/949/concepts/line-category/60
      - http://data.europa.eu/949/concepts/line-category/70
      - http://data.europa.eu/949/concepts/line-category/80
      - http://data.europa.eu/949/concepts/line-category/90
    linesideDistanceIndication:
      type: string
      format: uri
      description: 'Indication of types of appearance of track lineside distance indications. (RINF register parameter index: 1.1.1.0.0.3)'
      x-ngsi:
        type: Relationship
    localRulesOrRestrictions:
      type: boolean
      description: 'Existence of rules and restrictions of a strictly local nature (RINF register parameter index: 1.1.1.4.1, 1.2.3.1)'
      x-ngsi:
        type: Property
    localRulesOrRestrictionsDoc:
      type: string
      format: uri
      description: 'Electronic document available from the IM stored by the Agency providing additional information. (RINF register parameter index: 1.1.1.4.2, 1.2.3.2)'
      x-ngsi:
        type: Relationship
    magneticBraking:
      type: string
      format: uri
      description: 'Indication of limitations on the use of magnetic brakes. (RINF register parameter index: 1.1.1.1.6.3, 1.2.1.0.4.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Magnetic Braking'' SKOS concept scheme (http://data.europa.eu/949/concepts/magnetic-braking/MagneticBraking), 5 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/magnetic-braking/10
      - http://data.europa.eu/949/concepts/magnetic-braking/20
      - http://data.europa.eu/949/concepts/magnetic-braking/30
      - http://data.europa.eu/949/concepts/magnetic-braking/40
      - http://data.europa.eu/949/concepts/magnetic-braking/50
    magneticBrakingConditionsDocument:
      type: string
      format: uri
      description: 'Electronic document available in two EU languages from the IM stored by the Agency with conditions for the use of magnetic brakes identified in 1.1.1.1.6.3. (RINF register parameter index: 1.1.1.1.6.5)'
      x-ngsi:
        type: Relationship
    maxPermittedTrainLength:
      type: number
      description: "Maximum train length in meters allowed on a section of line, without special permission, for the operation of freight trains. \n                            In accordance with Regulation (EU) 2024/1679, Article 15(2)(c), this maximum length must be supported by the infrastructure manager's ability \n                            to allocate sufficient train paths for freight trains of at least 740 meters (including the locomotive or locomotives), as required for the TEN-T network."
      x-ngsi:
        type: Property
    maximumAltitude:
      type: number
      description: 'Highest point of the section of line above sea level in reference to Normal Amsterdam''s Peil (NAP). (RINF register parameter index: 1.1.1.1.2.7)'
      x-ngsi:
        type: Property
    maximumBrakingDistance:
      type: integer
      description: 'The maximum value of the braking distance [in metres] of a train shall be given for the maximum line speed. (RINF register parameter index: 1.1.1.3.11.1)'
      x-ngsi:
        type: Property
    maximumPermittedSpeed:
      type: integer
      description: 'Nominal maximum operational speed on the line as a result of infrastructure, energy and control, command signalling subsystem characteristics expressed in kilometres/hour. (RINF register parameter index: 1.1.1.1.2.5)'
      x-ngsi:
        type: Property
    maximumTrainDeceleration:
      type: number
      description: 'Limit for longitudinal track resistance given as a maximum allowed train deceleration and expressed in metres per square second. (RINF register parameter index: 1.1.1.1.6.1)'
      x-ngsi:
        type: Property
    minimumHorizontalRadius:
      type: number
      description: 'Radius of the smallest horizontal curve of the track in metres. (RINF register parameter index: 1.1.1.1.3.7, 1.2.2.0.3.2)'
      x-ngsi:
        type: Property
    minimumWheelDiameter:
      type: integer
      description: 'Maximum unguided length of fixed obtuse crossings is based on a minimum wheel diameter in service expressed in millimetres. (RINF register parameter index: 1.1.1.1.5.2)'
      x-ngsi:
        type: Property
    nationalLoadCapability:
      type: string
      description: 'National classification for load capability (RINF register parameter index: 1.1.1.1.2.4.1)'
      x-ngsi:
        type: Property
    otherCantDeficiencyBasicSSP:
      type: string
      format: uri
      description: |-
        Essential information for drivers of trains with a worse (lower) tolerated cant deficiency than those for which the ETCS trackside provides SSP (Static Speed Profiles) in conjunction with parameter Cant Deficiency used for the basic SSP.
        According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.14.1, 1.2.1.1.1.14.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Cant Deficiencies - Static Speed Profile Categories (Basic and Specific, type 1)' SKOS concept scheme (http://data.europa.eu/949/concepts/cant-deficiencies/CantDeficiencies), 11 concepts, enumerated below from era-skos.
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/cant-deficiencies/100
      - http://data.europa.eu/949/concepts/cant-deficiencies/130
      - http://data.europa.eu/949/concepts/cant-deficiencies/150
      - http://data.europa.eu/949/concepts/cant-deficiencies/165
      - http://data.europa.eu/949/concepts/cant-deficiencies/180
      - http://data.europa.eu/949/concepts/cant-deficiencies/210
      - http://data.europa.eu/949/concepts/cant-deficiencies/225
      - http://data.europa.eu/949/concepts/cant-deficiencies/245
      - http://data.europa.eu/949/concepts/cant-deficiencies/275
      - http://data.europa.eu/949/concepts/cant-deficiencies/300
      - http://data.europa.eu/949/concepts/cant-deficiencies/80
    otherPantographHead:
      type: string
      format: uri
      description: 'Indication of pantograph heads which are allowed to be used. (RINF register parameter index: 1.1.1.2.3.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Other Pantograph Heads'' SKOS concept scheme (http://data.europa.eu/949/concepts/other-pantograph-heads/OtherPantographHeads), 11 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/other-pantograph-heads/10
      - http://data.europa.eu/949/concepts/other-pantograph-heads/100
      - http://data.europa.eu/949/concepts/other-pantograph-heads/110
      - http://data.europa.eu/949/concepts/other-pantograph-heads/120
      - http://data.europa.eu/949/concepts/other-pantograph-heads/130
      - http://data.europa.eu/949/concepts/other-pantograph-heads/140
      - http://data.europa.eu/949/concepts/other-pantograph-heads/20
      - http://data.europa.eu/949/concepts/other-pantograph-heads/30
      - http://data.europa.eu/949/concepts/other-pantograph-heads/40
      - http://data.europa.eu/949/concepts/other-pantograph-heads/70
      - http://data.europa.eu/949/concepts/other-pantograph-heads/90
    otherTrainProtection:
      type: string
      format: uri
      description: 'Indication of existence of other system than ETCS for degraded situation. (RINF register parameter index: 1.1.1.3.10.2, 1.2.1.1.9.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Other Protection Control and Warnings'' SKOS concept scheme (http://data.europa.eu/949/concepts/other-protection-control-warning/OtherProtectionControlWarnings), 47 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/other-protection-control-warning/01
      - http://data.europa.eu/949/concepts/other-protection-control-warning/02
      - http://data.europa.eu/949/concepts/other-protection-control-warning/04
      - http://data.europa.eu/949/concepts/other-protection-control-warning/07
      - http://data.europa.eu/949/concepts/other-protection-control-warning/09
      - http://data.europa.eu/949/concepts/other-protection-control-warning/10
      - http://data.europa.eu/949/concepts/other-protection-control-warning/100
      - http://data.europa.eu/949/concepts/other-protection-control-warning/12
      - http://data.europa.eu/949/concepts/other-protection-control-warning/13
      - http://data.europa.eu/949/concepts/other-protection-control-warning/16
      - http://data.europa.eu/949/concepts/other-protection-control-warning/19
      - http://data.europa.eu/949/concepts/other-protection-control-warning/21
      - http://data.europa.eu/949/concepts/other-protection-control-warning/23
      - http://data.europa.eu/949/concepts/other-protection-control-warning/25
      - http://data.europa.eu/949/concepts/other-protection-control-warning/26
      - http://data.europa.eu/949/concepts/other-protection-control-warning/27
      - http://data.europa.eu/949/concepts/other-protection-control-warning/28
      - http://data.europa.eu/949/concepts/other-protection-control-warning/29
      - http://data.europa.eu/949/concepts/other-protection-control-warning/30
      - http://data.europa.eu/949/concepts/other-protection-control-warning/32
      - http://data.europa.eu/949/concepts/other-protection-control-warning/33
      - http://data.europa.eu/949/concepts/other-protection-control-warning/34
      - http://data.europa.eu/949/concepts/other-protection-control-warning/36
      - http://data.europa.eu/949/concepts/other-protection-control-warning/37
      - http://data.europa.eu/949/concepts/other-protection-control-warning/38
      - http://data.europa.eu/949/concepts/other-protection-control-warning/39
      - http://data.europa.eu/949/concepts/other-protection-control-warning/40
      - http://data.europa.eu/949/concepts/other-protection-control-warning/41
      - http://data.europa.eu/949/concepts/other-protection-control-warning/42
      - http://data.europa.eu/949/concepts/other-protection-control-warning/43
      - http://data.europa.eu/949/concepts/other-protection-control-warning/44
      - http://data.europa.eu/949/concepts/other-protection-control-warning/45
      - http://data.europa.eu/949/concepts/other-protection-control-warning/46
      - http://data.europa.eu/949/concepts/other-protection-control-warning/47
      - http://data.europa.eu/949/concepts/other-protection-control-warning/48
      - http://data.europa.eu/949/concepts/other-protection-control-warning/49
      - http://data.europa.eu/949/concepts/other-protection-control-warning/50
      - http://data.europa.eu/949/concepts/other-protection-control-warning/51
      - http://data.europa.eu/949/concepts/other-protection-control-warning/52
      - http://data.europa.eu/949/concepts/other-protection-control-warning/53
      - http://data.europa.eu/949/concepts/other-protection-control-warning/55
      - http://data.europa.eu/949/concepts/other-protection-control-warning/56
      - http://data.europa.eu/949/concepts/other-protection-control-warning/57
      - http://data.europa.eu/949/concepts/other-protection-control-warning/58
      - http://data.europa.eu/949/concepts/other-protection-control-warning/59
      - http://data.europa.eu/949/concepts/other-protection-control-warning/60
      - http://data.europa.eu/949/concepts/other-protection-control-warning/61
    partOfTENT:
      type: string
      format: uri
      description: Links an element to its TEN-T network classification, which includes network level, type of traffic, and European transport corridor information.
      x-ngsi:
        type: Relationship
    permittedContactForce:
      type: string
      description: 'Indication of contact force allowed expressed in newton. (RINF register parameter index: 1.1.1.2.5.2)'
      x-ngsi:
        type: Property
    profileNumberSemiTrailers:
      type: string
      format: uri
      description: 'Coding for combined transport for semi-trailers (for all freight and mixed-traffic lines) in accordance with the specification referenced in Appendix A-1, index [B]. (RINF register parameter index: 1.1.1.1.3.5) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Profile Numbers for Semi-Trailers'' SKOS concept scheme (http://data.europa.eu/949/concepts/profile-num-semi-trailers/ProfileNumbersSemiTrailers), 35 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/10
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/100
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/110
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/120
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/130
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/140
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/15
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/150
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/160
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/161
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/162
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/165
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/170
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/174
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/18
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/180
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/190
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/20
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/200
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/210
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/220
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/230
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/240
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/242
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/245
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/260
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/270
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/30
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/40
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/50
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/60
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/69
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/70
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/80
      - http://data.europa.eu/949/concepts/profile-num-semi-trailers/90
    profileNumberSwapBodies:
      type: string
      format: uri
      description: 'Coding for combined transport with swap bodies (for all freight and mixed-traffic lines) in accordance with the specification referenced in Appendix A-1, index [B] (RINF register parameter index: 1.1.1.1.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Profile Numbers for Swap Bodies'' SKOS concept scheme (http://data.europa.eu/949/concepts/profile-num-swap-bodies/ProfileNumbersSwapBodies), 35 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/10
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/100
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/110
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/120
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/130
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/140
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/15
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/150
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/160
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/161
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/162
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/165
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/170
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/174
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/18
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/180
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/189
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/190
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/20
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/200
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/210
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/220
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/230
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/240
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/242
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/245
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/260
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/270
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/30
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/40
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/50
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/60
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/70
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/80
      - http://data.europa.eu/949/concepts/profile-num-swap-bodies/90
    protectionLegacySystem:
      type: string
      format: uri
      description: 'Indication of which class B system is installed. (RINF register parameter index: 1.1.1.3.5.3, 1.2.1.1.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Train Protection Legacy Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/train-protection-legacy-systems/TrainProtectionLegacySystems), 136 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/00
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/01
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/02
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/03
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/04
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/05
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/06
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/07
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/08
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/09
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/10
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/11
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/12
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/13
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/14
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/15
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/16
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/17
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/18
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/19
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/20
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/21
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/22
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/23
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/24
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/25
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/26
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/27
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/28
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/29
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/30
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/31
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/32
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/33
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/34
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/35
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/36
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/37
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/38
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/39
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/40
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/41
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/42
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/43
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/44
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/45
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/46
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/47
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/48
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/49
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/50
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/51
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/52
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/53
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/54
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/55
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/56
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/57
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/58
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/59
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/60
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/61
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/2-Systeme-ZBS-mit-Fahrzeuggerat-Zub242t-der-Siemens-AG-und-mechanische-Fahrsperre
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/3SL-2M
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ALSN-KLUB-U
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ALSN-KPD-3PV
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ALSN-and-EPV-KPD-3PA
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATB-ATB-EG-met-Vv-functionaliteit
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATC
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATESS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATESS-BRS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATF
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATP-RSDD-SCMT
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATP00-9G016AF-Baseline-1-2-8
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/AWS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/BL3-version-2-4-0A
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/CA
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Crocodile-Ebicab
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/DK-STM-ZUB-123
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/EBULA
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/EDA-3100-ELM-2003
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ETCS-L1-LS-KVB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Ebicab-500
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Ebicab-500-600
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Ebicab-600
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Ebicab-700
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Ebicab-900
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/EuroSIGNUM
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/EuroZUB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/GNT-Geschwindigkeitsuberwachung-fur-NeiTech-ZugeZub-262
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/GNT-ZUB-262
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/GSMR
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/INDUSI-PZB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Indusi-PZB-PZB-90-I60R
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Integra-Signum
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Integra-ZUB-262
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/KARM
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/LZB-LZB-L72-and-LZB-L72-CE-I
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/LZB80E
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/MEMOR
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/MIREL-RM2
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/MIREL-VZ1
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Mirel
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/No-Class-B-train-radio-systems-fitted-AWS-trainborne-equipment-is-fitted-TPWS-train-sub-system-is-provided
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/PZB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/PZB-I60R
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/PZB-LZB80E
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/RS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Radio-Stop
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SA
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SCMT-07-02
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SIFA
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SSB--SCMT-SSC-BL3
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SSC-BL3
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SSC-SCMT-BL3
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM-A-KVB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM-ATC-2
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM-LZB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM1N-3R2
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM2N-ATP-VR-RHK
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Systeme-SACEM-et-KCVB-ligne-A-du-RER
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/TACHYMETRIE
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/TBL1
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/TBL2
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/TPWS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Tripcock
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/VAD
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/VEPS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/VEPS-V-1-5-1-6
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ZSL90
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ZUB-262
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ZUB-262-ct-Bistandard-TRAINGUARD200-Signum
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ZUB-262ct
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ZUB-262ct-Integra
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/nav-informacijas
    publicNetworkRoaming:
      type: boolean
      description: "Existence of roaming to a public network.\n                         \n                         In case of Y, provide the name of the public network(s) under parameter Details on GSM-R roaming to public networks. (RINF register parameter index: 1.1.1.3.3.6, 1.2.1.1.2.6)"
      x-ngsi:
        type: Property
    publicNetworkRoamingDetails:
      type: string
      description: 'If roaming to public networks is configured, please indicate to which networks, for which users and in which areas. (RINF register parameter index: 1.1.1.3.3.7, 1.2.1.1.2.7)'
      x-ngsi:
        type: Property
    radioNetworkId:
      type: string
      description: 'Unique identification of the GSM-R network the calling mobile station has to register with, as defined in the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.3.12, 1.2.1.1.2.13)'
      x-ngsi:
        type: Property
    railInclination:
      type: string
      format: uri
      description: 'An angle defining the inclination of the head of a rail relative to the running surface. (RINF register parameter index: 1.1.1.1.4.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Rail Inclinations'' SKOS concept scheme (http://data.europa.eu/949/concepts/rail-inclinations/RailInclinations), 22 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/rail-inclinations/0
      - http://data.europa.eu/949/concepts/rail-inclinations/10
      - http://data.europa.eu/949/concepts/rail-inclinations/20
      - http://data.europa.eu/949/concepts/rail-inclinations/25
      - http://data.europa.eu/949/concepts/rail-inclinations/30
      - http://data.europa.eu/949/concepts/rail-inclinations/40
      - http://data.europa.eu/949/concepts/rail-inclinations/50
      - http://data.europa.eu/949/concepts/rail-inclinations/60
      - http://data.europa.eu/949/concepts/rail-inclinations/70
      - http://data.europa.eu/949/concepts/rail-inclinations/80
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/100
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/110
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/120
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/130
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/140
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/150
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/160
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/170
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/180
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/20-30-40
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/20-40
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/40-20
    redLightsRequired:
      type: boolean
      description: 'Sections where permissive driving is possible in accordance with point 4.2.2.1.2 of TSI OPE (RINF register parameter index: 1.1.1.1.7.10)'
      x-ngsi:
        type: Property
    safeConsistLengthInformationNecessary:
      type: string
      format: uri
      description: 'Indication whether safe consist train length information from on-board is required to access the line for safety reasons and the required safety integrity level. (RINF register parameter index: 1.1.1.3.2.11, 1.2.1.1.1.11) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Safe Consistent Length required with SIL'' SKOS concept scheme (http://data.europa.eu/949/concepts/safe-consist-length/SafeConsistLengthNecessary), 3 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/safe-consist-length/00
      - http://data.europa.eu/949/concepts/safe-consist-length/02
      - http://data.europa.eu/949/concepts/safe-consist-length/04
    specificInformation:
      type: string
      description: 'Any relevant information from the IM relating to the line layout (RINF register parameter index: 1.1.1.1.3.5.1)'
      x-ngsi:
        type: Property
    standardCombinedTransportContainers:
      type: string
      format: uri
      description: 'Coding for combined transport for containers (for all freight and mixed-traffic lines) in accordance with the specification referenced in Appendix A-1, index [B] (RINF register parameter index: 1.1.1.1.3.8) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Standard combined transport containers'' SKOS concept scheme (http://data.europa.eu/949/concepts/standard-combined-transport-containers/StandardCombinedTransportContainers), 100 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/00
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/01
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/02
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/03
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/04
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/05
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/06
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/07
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/08
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/09
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/10
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/11
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/12
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/13
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/14
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/15
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/16
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/17
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/18
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/19
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/20
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/21
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/22
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/23
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/24
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/25
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/26
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/27
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/28
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/29
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/30
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/31
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/32
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/33
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/34
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/35
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/36
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/37
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/38
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/39
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/40
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/41
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/42
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/43
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/44
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/45
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/46
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/47
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/48
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/49
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/50
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/51
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/52
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/53
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/54
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/55
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/56
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/57
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/58
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/59
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/60
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/61
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/62
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/63
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/64
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/65
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/66
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/67
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/68
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/69
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/70
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/71
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/72
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/73
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/74
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/75
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/76
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/77
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/78
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/79
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/80
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/81
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/82
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/83
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/84
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/85
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/86
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/87
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/88
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/89
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/90
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/91
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/92
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/93
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/94
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/95
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/96
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/97
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/98
      - http://data.europa.eu/949/concepts/standard-combined-transport-containers/99
    standardCombinedTransportRollerUnits:
      type: string
      format: uri
      description: 'Coding for combined transport for roller units (for all freight and mixed-traffic lines) in accordance with the specification referenced in Appendix A-1, index [B] (RINF register parameter index: 1.1.1.1.3.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Standard combined transport profile numbers for roller units'' SKOS concept scheme (http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/StandardCombinedTransportRollerUnits), 33 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/00
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/01
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/02
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/03
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/04
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/05
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/06
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/07
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/08
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/09
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/10
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/11
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/12
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/13
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/14
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/15
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/16
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/17
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/18
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/19
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/20
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/21
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/22
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/23
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/24
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/25
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/26
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/27
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/28
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/29
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/30
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/31
      - http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/32
    structureCheckLocation:
      type: number
      description: 'Localisation of structures requiring specific checks (RINF register parameter index: 1.1.1.1.2.4.3)'
      x-ngsi:
        type: Property
    temperatureRange:
      type: string
      format: uri
      description: 'Temperature range for unrestricted access to the line. (RINF register parameter index: 1.1.1.1.2.6) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Temperature ranges'' SKOS concept scheme (http://data.europa.eu/949/concepts/temperature-ranges/TemperatureRanges), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/temperature-ranges/10
      - http://data.europa.eu/949/concepts/temperature-ranges/20
      - http://data.europa.eu/949/concepts/temperature-ranges/30
      - http://data.europa.eu/949/concepts/temperature-ranges/40
    tenClassification:
      type: string
      format: uri
      description: 'Indication of the part of the trans-European network the infrastructure element belongs to. (RINF register parameter index: 1.1.1.1.2.1, 1.2.1.0.2.1, 1.2.1.0.6.3, 1.2.2.0.0.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''TEN Classifications'' SKOS concept scheme (http://data.europa.eu/949/concepts/ten-classifications/TENClassifications), 6 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/ten-classifications/10
      - http://data.europa.eu/949/concepts/ten-classifications/20
      - http://data.europa.eu/949/concepts/ten-classifications/30
      - http://data.europa.eu/949/concepts/ten-classifications/40
      - http://data.europa.eu/949/concepts/ten-classifications/50
      - http://data.europa.eu/949/concepts/ten-classifications/60
    trackDirection:
      type: string
      format: uri
      description: |-
        The normal running direction is:
        - the same as the direction defined by the start and end of the SoL: (N)
        - the opposite to the direction defined by the start and end of the SoL: (O)
        - both directions: (B) (RINF register parameter index: 1.1.1.0.0.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Track Running Directions' SKOS concept scheme (http://data.europa.eu/949/concepts/track-running-directions/TrackRunningDirections), 3 concepts, enumerated below from era-skos.
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/track-running-directions/10
      - http://data.europa.eu/949/concepts/track-running-directions/20
      - http://data.europa.eu/949/concepts/track-running-directions/30
    trackId:
      type: string
      description: 'Unique track identification or unique track number within operational point or section of line (RINF register parameter index: 1.1.1.0.0.1, 1.2.1.0.0.2)'
      x-ngsi:
        type: Property
    trackLoadCapability:
      type: object
      description: 'Relates the track with the class LoadCapability. A combination of the line category and speed at the weakest point of the track. (RINF register parameter index: 1.1.1.1.2.4) Embeds era:LoadCapability (source ''stub'' value class, not separately identified).'
      x-ngsi:
        type: Property
      properties:
        loadCapabilityLineCategory:
          type: string
          format: uri
          description: "Part of the load capability of a track that corresponds to the line category of the load model. \nThe load capability is a value selected from the list of load models representing the line category which is amended by value of speed [km/h] permitted for a specific load model. The list of values may also be Route Availability which is amended by value of speed [miles/h] permitted for a specific load model. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open."
          x-ngsi:
            type: Property
        loadCapabilitySpeed:
          type: integer
          description: Part of the load capability of a track that corresponds to the speed of the load model
          x-ngsi:
            type: Property
    trackPhaseInfo:
      type: object
      description: 'Relates the Track with PhaseInfo. Indication of required several information on phase separation. (RINF register parameter index: 1.1.1.2.4.1.2) Embeds era:PhaseInfo (source ''stub'' value class, not separately identified).'
      x-ngsi:
        type: Property
      properties:
        phaseInfoDistanceType:
          type: string
          description: Part of the phase info of a track that corresponds to the single selection of 'MIN=minimum' or 'MAX=maximum' to show whether the length is a minimum distance between the inner contact strips of the pantographs or a maximum distance between the outer contact strips of the pantographs. Multiple strings for this parameter are accepted.
          x-ngsi:
            type: Property
        phaseInfoKm:
          type: number
          description: Part of the phase info of a track that indicates the location from the start of the line where the new value is valid.
          x-ngsi:
            type: Property
        phaseInfoLength:
          type: integer
          description: Part of the phase info of a track that corresponds to the length of the phase separation in metres.
          x-ngsi:
            type: Property
        phaseInfoPantographLowered:
          type: boolean
          description: Part of the phase info of a track that shows whether a pantograph has to be lowered.
          x-ngsi:
            type: Property
        phaseInfoSwitchOffBreaker:
          type: boolean
          description: Part of the phase info of a track that shows whether the breaker has to be switched off.
          x-ngsi:
            type: Property
    trackRaisedPantographsDistanceAndSpeed:
      type: object
      description: 'Indication of maximum number of raised pantographs per train allowed and minimum spacing centre line to centre line of adjacent pantograph heads, expressed in metres, at the given speed. (RINF register parameter index: 1.1.1.2.3.3) Embeds era:RaisedPantographsDistanceAndSpeed (source ''stub'' value class, not separately identified).'
      x-ngsi:
        type: Property
      properties:
        raisedPantographsDistance:
          type: integer
          description: Part of the raised pantographs distance and speed of a track that corresponds to the minimum distance between pantographs, in metres.
          x-ngsi:
            type: Property
        raisedPantographsNumber:
          type: integer
          description: Part of the raised pantographs distance and speed of a track that corresponds to the number of pantographs.
          x-ngsi:
            type: Property
        raisedPantographsSpeed:
          type: integer
          description: Indication of maximum number of raised pantographs per train allowed and minimum spacing centre line to centre line of adjacent pantograph heads, expressed in metres, at the given speed.
          x-ngsi:
            type: Property
    trackSystemSeparationInfo:
      type: object
      description: 'Indication of required several information on system separation (RINF register parameter index: 1.1.1.2.4.2.2) Embeds era:SystemSeparationInfo (source ''stub'' value class, not separately identified).'
      x-ngsi:
        type: Property
      properties:
        systemSeparationInfoKm:
          type: number
          description: |-
            Part of the system separation info of a track. Indicates the location from the start of the line where the new value is valid.
            The system separation info is the Indication of required several information on system separation.
          x-ngsi:
            type: Property
        systemSeparationInfoLength:
          type: integer
          description: |-
            Part of the system separation info of a track that shows the length of the system separation in metres.
            The system separation info is the Indication of required several information on system separation.
          x-ngsi:
            type: Property
        systemSeparationInfoPantographLowered:
          type: boolean
          description: |-
            Part of the system separation info of a track that shows whether the pantograph has to be lowered.
            The system separation info is the Indication of required several information on system separation.
          x-ngsi:
            type: Property
        systemSeparationInfoSwitchOffBreaker:
          type: boolean
          description: |-
            Part of the system separation info of a track that shows whether the breaker has to be switched off.
            The system separation info is the Indication of required several information on system separation.
          x-ngsi:
            type: Property
    tracksideHabd:
      type: string
      format: uri
      description: Link between the running track and the HABD, covering the RINF parameters 1.1.1.1.7.(5-9)
      x-ngsi:
        type: Relationship
    trainDetectionSystem:
      type: string
      format: uri
      description: Technical characteristics of the train detection systems installed in the section of line.
      x-ngsi:
        type: Relationship
    tsiMagneticFields:
      type: boolean
      description: 'Indication whether rules exist and are compliant with the TSI. (RINF register parameter index: 1.1.1.3.9.1, 1.2.1.1.8.1)'
      x-ngsi:
        type: Property
    tsiPantographHead:
      type: string
      format: uri
      description: 'Indication of TSI compliant pantograph heads which are allowed to be used. (RINF register parameter index: 1.1.1.2.3.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''CompliantPantograph Heads'' SKOS concept scheme (http://data.europa.eu/949/concepts/compliant-pantograph-heads/CompliantPantographHeads), 6 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/10
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/20
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/30
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/40
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/50
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/eratv/40
    tsiSwitchCrossing:
      type: boolean
      description: 'Switches and crossings are maintained to in service limit dimension as specified in TSI. (RINF register parameter index: 1.1.1.1.5.1)'
      x-ngsi:
        type: Property
    tsiTractionHarmonics:
      type: boolean
      description: 'Indication whether rules exist and are compliant with the TSI. (RINF register parameter index: 1.1.1.3.9.2, 1.2.1.1.8.2)'
      x-ngsi:
        type: Property
    usesGroup555:
      type: boolean
      description: 'Indication if group 555 is used trackside or whether onboard has Voice SIM Card support for Group ID 555. (RINF register parameter index: 1.1.1.3.3.4, 1.2.1.1.2.4)'
      x-ngsi:
        type: Property
    vehicleTypesCompatibleTrafficLoad:
      type: array
      items:
        type: string
        format: uri
        description: 'The infrastructure managers shall provide through RINF the information to the RU regarding list of vehicle types compatible with the route for which they have already verified compatibility for parameter Traffic load and load carrying capacity of infrastructure and train detection systems, where such information is available. (RINF register parameter index: 1.1.1.5.1) Target type (VehicleType) is not published as its own SDM model in this RINF pass.'
        x-ngsi:
          type: Relationship
      description: 'The infrastructure managers shall provide through RINF the information to the RU regarding list of vehicle types compatible with the route for which they have already verified compatibility for parameter Traffic load and load carrying capacity of infrastructure and train detection systems, where such information is available. (RINF register parameter index: 1.1.1.5.1) Target type (VehicleType) is not published as its own SDM model in this RINF pass.'
      x-ngsi:
        type: Relationship
    vehiclesCompatibleTrafficLoad:
      type: array
      items:
        type: string
        format: uri
        description: 'The infrastructure managers shall provide through RINF the information or a document to the RU regarding list of vehicles compatible with the route for which they have already verified compatibility for parameter Traffic load and load carrying capacity of infrastructure and train detection systems, where such information is available. (RINF register parameter index: 1.1.1.5.2) Target type (Vehicle) is not published as its own SDM model in this RINF pass.'
        x-ngsi:
          type: Relationship
      description: 'The infrastructure managers shall provide through RINF the information or a document to the RU regarding list of vehicles compatible with the route for which they have already verified compatibility for parameter Traffic load and load carrying capacity of infrastructure and train detection systems, where such information is available. (RINF register parameter index: 1.1.1.5.2) Target type (Vehicle) is not published as its own SDM model in this RINF pass.'
      x-ngsi:
        type: Relationship
    verificationCCS:
      type: string
      description: 'Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.3.1.1)'
      x-ngsi:
        type: Property
    verificationENE:
      type: string
      description: 'Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.2.1.1)'
      x-ngsi:
        type: Property
    verificationINF:
      type: string
      description: 'Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.1.1, 1.2.1.0.1.1, 1.2.2.0.1.1)'
      x-ngsi:
        type: Property
    voiceRadioCompatible:
      type: string
      format: uri
      description: 'Radio requirements used for demonstrating technical compatibility voice. (RINF register parameter index: 1.1.1.3.3.9, 1.2.1.1.2.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Radio System Compatibilities Voice'' SKOS concept scheme (http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/RadioSystemCompatibilitiesVoice), 17 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/eratv/radio-system-compatibilities-voice/200
      - http://data.europa.eu/949/concepts/eratv/radio-system-compatibilities-voice/210
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/10
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/100
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/110
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/120
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/130
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/140
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/150
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/160
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/180
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/190
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/20
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/50
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/60
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/70
      - http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/80
    wheelSetGauge:
      type: string
      format: uri
      description: 'A single value expressed in millimetres that identifies the track gauge. (RINF register parameter index: 1.1.1.1.4.1, 1.2.1.0.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Nominal Track Gauges'' SKOS concept scheme (http://data.europa.eu/949/concepts/nominal-track-gauges/NominalTrackGauges), 8 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/nominal-track-gauges/10
      - http://data.europa.eu/949/concepts/nominal-track-gauges/20
      - http://data.europa.eu/949/concepts/nominal-track-gauges/30
      - http://data.europa.eu/949/concepts/nominal-track-gauges/40
      - http://data.europa.eu/949/concepts/nominal-track-gauges/50
      - http://data.europa.eu/949/concepts/nominal-track-gauges/60
      - http://data.europa.eu/949/concepts/nominal-track-gauges/70
      - http://data.europa.eu/949/concepts/nominal-track-gauges/80
    accelerationLevelCrossing:
      type: string
      format: uri
      description: 'Existence of limit for acceleration of train if stopping or recovering speed close to a level crossing expressed in a specific reference acceleration curve. (RINF register parameter index: 1.1.1.1.7.3)'
      x-ngsi:
        type: Relationship
    connectedTo:
      type: string
      format: uri
      description: 'Represents a bidirectional connection between two Track instances. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)'
      x-ngsi:
        type: Relationship
    etcsNationalPacket44Function:
      type: string
      format: uri
      description: 'Indication whether data for national applications is transmitted between track and train. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS national packet 44 application function'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/ETCSNationalPacket44Functions), 33 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/01
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/02
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/03
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/04
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/05
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/06
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/07
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/08
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/09
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/10
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/100
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/101
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/102
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/103
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/11
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/12
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/13
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/14
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/15
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/150
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/16
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/17
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/18
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/20
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/200
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/21
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/210
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/39
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/44
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/50
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/97
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/98
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/99
    etcsRestrictionsConditionsDoc:
      type: string
      format: uri
      description: Indication of the document where restrictions or conditions due to partial compliance with the TSI CCS are described.
      x-ngsi:
        type: Relationship
    switchProtectControlWarning:
      type: boolean
      description: 'Indication whether a switch over between different systems whilst running exists. (RINF register parameter index: 1.1.1.3.8.1, 1.2.1.1.7.1)'
      x-ngsi:
        type: Property
    switchRadioSystem:
      type: boolean
      description: 'Indication whether a switch over between different radio systems and no communication system whilst running exists. (RINF register parameter index: 1.1.1.3.8.2, 1.2.1.1.7.2)'
      x-ngsi:
        type: Property
    belongsTo:
      type: string
      format: uri
      description: Indicates that an infrastructure element belongs to a certain subset that contains common characteristics. Target type (CommonCharacteristicsSubset) is not published as its own SDM model in this RINF pass.
      x-ngsi:
        type: Relationship
    canonicalURI:
      type: string
      description: |-
        The canonical URI is defined for each instance of an Infrastructure element, e.g. section of line, operational point, track, tunnel, siding.
        Objects of the infrastructure generated through RML mappings include (when provided) their validity start and end dates. With its identifier, plus all identifiers of its parent elements, and its validity dates, a hash URI is generated.
        The canonical URI is the element's URI with its identifiers and without the validity dates. All of the hash URIs of an element point to its canonical URI.
        Additionally, SoLs point to the canonical URIs of their start OP and end OP.
      x-ngsi:
        type: Property
    exemptSpecialVehiclesFromATO:
      type: boolean
      description: Indicates whether special vehicles are exempted from the need to install ATO (Automatic Train Operation) for this infrastructure element.
      x-ngsi:
        type: Property
    exemptSpecialVehiclesFromETCS:
      type: boolean
      description: Indicates whether special vehicles are exempted from the need to install ETCS (European Train Control System) for this infrastructure element.
      x-ngsi:
        type: Property
    exemptSpecialVehiclesFromRMR:
      type: boolean
      description: Indicates whether special vehicles are exempted from the need to install RMR (Railway Mobile Radio) for this infrastructure element.
      x-ngsi:
        type: Property
    hasPart:
      type: array
      items:
        type: string
        format: uri
        description: |-
          Indicates that an infrastructure element is composed of one or more other (distinct) infrastructure elements.
          This property is used to represent part-whole relationships between infrastructure elements.
          An element cannot be a part of itself.
        x-ngsi:
          type: Relationship
      description: |-
        Indicates that an infrastructure element is composed of one or more other (distinct) infrastructure elements.
        This property is used to represent part-whole relationships between infrastructure elements.
        An element cannot be a part of itself.
      x-ngsi:
        type: Relationship
    hashSource:
      type: string
      description: This property indicates for each infrastructure element, the source, i.e. the identifier  or key that was input to the hash function in order to generate the hash value that is part of the hash URI.
      x-ngsi:
        type: Property
    inCountry:
      type: string
      format: uri
      description: 'Indicates the country in which an entity resides. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    infrastructureManager:
      type: string
      format: uri
      description: Relates a subset with common characteristics with its IM, represented by an instance of organisation role that points to the infrastructure manager concept in the taxonomy.
      x-ngsi:
        type: Relationship
    isPartOf:
      type: array
      items:
        type: string
        format: uri
        description: |-
          Indicates that an infrastructure element is a part of another (distinct) infrastructure element.
          An element cannot be part of itself.
          This property is the inverse of era:hasPart and represents the partial or whole-part relationship between infrastructure elements.
        x-ngsi:
          type: Relationship
      description: |-
        Indicates that an infrastructure element is a part of another (distinct) infrastructure element.
        An element cannot be part of itself.
        This property is the inverse of era:hasPart and represents the partial or whole-part relationship between infrastructure elements.
      x-ngsi:
        type: Relationship
    netReference:
      type: string
      format: uri
      description: The reference that a physical infrastructure element has it on the topology. It may be used to define the positioning or a representation as a point, line or area
      x-ngsi:
        type: Relationship
    operatingLanguage:
      type: string
      format: uri
      description: 'The language or languages used in daily operation by infrastructure manager and published in its Network Statement, for the communication of operational or safety related messages between the staff of the infrastructure manager and the railway undertaking. (RINF register parameter index: 1.1.0.0.1.2, 1.2.0.0.0.8) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Language'' SKOS concept scheme (http://publications.europa.eu/resource/authority/language), 26 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://publications.europa.eu/resource/authority/language/BUL
      - http://publications.europa.eu/resource/authority/language/CES
      - http://publications.europa.eu/resource/authority/language/DAN
      - http://publications.europa.eu/resource/authority/language/DEU
      - http://publications.europa.eu/resource/authority/language/ELL
      - http://publications.europa.eu/resource/authority/language/ENG
      - http://publications.europa.eu/resource/authority/language/EST
      - http://publications.europa.eu/resource/authority/language/FIN
      - http://publications.europa.eu/resource/authority/language/FRA
      - http://publications.europa.eu/resource/authority/language/GLE
      - http://publications.europa.eu/resource/authority/language/HRV
      - http://publications.europa.eu/resource/authority/language/HUN
      - http://publications.europa.eu/resource/authority/language/ITA
      - http://publications.europa.eu/resource/authority/language/LAV
      - http://publications.europa.eu/resource/authority/language/LIT
      - http://publications.europa.eu/resource/authority/language/MLT
      - http://publications.europa.eu/resource/authority/language/NLD
      - http://publications.europa.eu/resource/authority/language/NOR
      - http://publications.europa.eu/resource/authority/language/POL
      - http://publications.europa.eu/resource/authority/language/POR
      - http://publications.europa.eu/resource/authority/language/RON
      - http://publications.europa.eu/resource/authority/language/RUS
      - http://publications.europa.eu/resource/authority/language/SLK
      - http://publications.europa.eu/resource/authority/language/SLV
      - http://publications.europa.eu/resource/authority/language/SPA
      - http://publications.europa.eu/resource/authority/language/SWE
    parameterApplicability:
      type: string
      format: uri
      description: Relates an infrastructure element or a common characteristics subset with the applicability of a certain parameter. Target type (ParameterApplicability) is not published as its own SDM model in this RINF pass.
      x-ngsi:
        type: Relationship
    primaryLocation:
      type: string
      format: uri
      description: 'Primary location code developed for information exchange in accordance with the TSIs relating to the telematics applications subsystem. (RINF register parameter index: 1.2.0.0.0.3)'
      x-ngsi:
        type: Relationship
    validity:
      type: string
      format: uri
      description: Relates a feature with a temporal feature to indicate a validity period. Target type (TemporalFeature) is not published as its own SDM model in this RINF pass.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Running track (era:RunningTrack''s own definition, verbatim, in the source ontology): A running track means any track used for train service movements; passing loops and meeting loops on plain line or track connections only required for train operation are not published Inherits attributes from era:Track/era:InfrastructureElement/era:Feature (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/RunningTrack/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### RunningTrack NGSI-v2 key-values Example

Here is an example of a RunningTrack in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RunningTrack:t1",
  "type": "RunningTrack",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "additionalBrakingInformationDocument": "urn:ngsi-ld:Document:doc1",
  "atoCommunicationSystem": "http://data.europa.eu/949/concepts/ato-commsys/gsmr",
  "atoGradeAutomation": "http://data.europa.eu/949/concepts/ato-grades-automation/0",
  "atoSystemVersion": "http://data.europa.eu/949/concepts/ato-s-versions/0",
  "automaticDroppingDeviceRequired": true,
  "bigMetalMass": true,
  "cantDeficiency": 10,
  "cantDeficiencyBasicSSP": "http://data.europa.eu/949/concepts/cant-deficiencies/100",
  "compatibilityProcedureDocument": "urn:ngsi-ld:Document:doc1",
  "conditionsSwitchClassBSystems": "urn:ngsi-ld:Document:doc1",
  "conditionsSwitchTrainProtectionSystems": "Standstill only, driver-initiated",
  "contactLineSystem": "urn:ngsi-ld:ContactLineSystem:t1-cls",
  "contactStripMaterial": "http://data.europa.eu/949/concepts/contact-strip-materials/10",
  "contactStripMaterialMetallicContent": 10,
  "dataRadioCompatible": "http://data.europa.eu/949/concepts/radio-system-compatibilities-data/10",
  "demonstrationENE": "EC-ENE-2026-0001",
  "demonstrationINF": "EC-INF-2026-0001",
  "distSignToPhaseEnd": 10,
  "documentRestrictionPositionContactLineSeparation": "urn:ngsi-ld:Document:doc1",
  "documentRestrictionPowerConsumption": "urn:ngsi-ld:Document:doc1",
  "eddyCurrentBraking": "http://data.europa.eu/949/concepts/eddy-current-braking/10",
  "eddyCurrentBrakingConditionsDocument": "urn:ngsi-ld:Document:doc1",
  "errorCorrectionsOnboard": "http://data.europa.eu/949/concepts/error-corrections/1021",
  "errorCorrectionsOnboardExplanation": "Error Corrections Onboard Explanation",
  "etcs": "urn:ngsi-ld:ETCS:t1-etcs",
  "etcsDegradedSituation": "http://data.europa.eu/949/concepts/etcs-situation/10",
  "flangeLubeForbidden": true,
  "freightCorridor": "http://data.europa.eu/949/concepts/freight-corridor/10",
  "gaugingCheckLocation": "km 42+300",
  "gaugingProfile": "http://data.europa.eu/949/concepts/gaugings/10",
  "gaugingTransversalDocument": "urn:ngsi-ld:Document:doc1",
  "gprsForETCS": true,
  "gprsImplementationArea": "Whole network",
  "gradientProfile": "0/1000 to 42+300, then 12/1000 to 45+000",
  "gsmRActiveMobiles": "http://data.europa.eu/949/concepts/gsmr-number-active-mobiles/10",
  "gsmRAdditionalInfo": "urn:ngsi-ld:Document:doc1",
  "gsmRNoCoverage": true,
  "gsmROptionalFunctions": "http://data.europa.eu/949/concepts/gsmr-optional-functions/10",
  "gsmRVersion": "http://data.europa.eu/949/concepts/gsmr-versions/00",
  "gsmrConstraintsOperateOnlyInCircuitSwitch": "Gsmr Constraints Operate Only In Circuit Switch",
  "gsmrForcedDeregistrationFunctionalNumber": true,
  "gsmrNetworkCoverage": "http://data.europa.eu/949/concepts/gsmr-networks/10",
  "hasAdditionalBrakingInformation": true,
  "hasBallast": true,
  "hasBridge": true,
  "hasHotAxleBoxDetector": true,
  "hasLevelCrossings": true,
  "hasPhaseSeparation": true,
  "hasSevereWeatherConditions": true,
  "hasSystemSeparation": true,
  "hasTSITrainDetection": true,
  "highSpeedLoadModelCompliance": true,
  "instructionsSwitchRadioSystems": "urn:ngsi-ld:Document:doc1",
  "isQuietRoute": true,
  "legacyRadioSystem": "http://data.europa.eu/949/concepts/legacy-radio-systems/01",
  "lineCategory": "http://data.europa.eu/949/concepts/line-category/10",
  "linesideDistanceIndication": "urn:ngsi-ld:LinesideDistanceIndication:ldi1",
  "localRulesOrRestrictions": true,
  "localRulesOrRestrictionsDoc": "urn:ngsi-ld:Document:doc1",
  "magneticBraking": "http://data.europa.eu/949/concepts/magnetic-braking/10",
  "magneticBrakingConditionsDocument": "urn:ngsi-ld:Document:doc1",
  "maxPermittedTrainLength": 400.0,
  "maximumAltitude": 180.0,
  "maximumBrakingDistance": 250,
  "maximumPermittedSpeed": 160,
  "maximumTrainDeceleration": 1.1,
  "minimumHorizontalRadius": 600.0,
  "minimumWheelDiameter": 760,
  "nationalLoadCapability": "C3 (national classification)",
  "otherCantDeficiencyBasicSSP": "http://data.europa.eu/949/concepts/cant-deficiencies/100",
  "otherPantographHead": "http://data.europa.eu/949/concepts/other-pantograph-heads/10",
  "otherTrainProtection": "http://data.europa.eu/949/concepts/other-protection-control-warning/01",
  "partOfTENT": "urn:ngsi-ld:TENTCorridor:corridor-rhinerhone",
  "permittedContactForce": "120",
  "profileNumberSemiTrailers": "http://data.europa.eu/949/concepts/profile-num-semi-trailers/10",
  "profileNumberSwapBodies": "http://data.europa.eu/949/concepts/profile-num-swap-bodies/10",
  "protectionLegacySystem": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00",
  "publicNetworkRoaming": true,
  "publicNetworkRoamingDetails": "Public Network Roaming Details",
  "radioNetworkId": "20801",
  "railInclination": "http://data.europa.eu/949/concepts/rail-inclinations/0",
  "redLightsRequired": true,
  "safeConsistLengthInformationNecessary": "http://data.europa.eu/949/concepts/safe-consist-length/00",
  "specificInformation": "No specific local operating information beyond standard rules.",
  "standardCombinedTransportContainers": "http://data.europa.eu/949/concepts/standard-combined-transport-containers/00",
  "standardCombinedTransportRollerUnits": "http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/00",
  "structureCheckLocation": 42.3,
  "temperatureRange": "http://data.europa.eu/949/concepts/temperature-ranges/10",
  "tenClassification": "http://data.europa.eu/949/concepts/ten-classifications/10",
  "trackDirection": "http://data.europa.eu/949/concepts/track-running-directions/10",
  "trackId": "1",
  "trackLoadCapability": {
    "loadCapabilityLineCategory": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
    "loadCapabilitySpeed": 160
  },
  "trackPhaseInfo": {
    "phaseInfoDistanceType": "MIN",
    "phaseInfoKm": 10.0,
    "phaseInfoLength": 400,
    "phaseInfoPantographLowered": true,
    "phaseInfoSwitchOffBreaker": true
  },
  "trackRaisedPantographsDistanceAndSpeed": {
    "raisedPantographsDistance": 250,
    "raisedPantographsNumber": 2,
    "raisedPantographsSpeed": 160
  },
  "trackSystemSeparationInfo": {
    "systemSeparationInfoKm": 10.0,
    "systemSeparationInfoLength": 400,
    "systemSeparationInfoPantographLowered": true,
    "systemSeparationInfoSwitchOffBreaker": true
  },
  "tracksideHabd": "urn:ngsi-ld:HABD:habd1",
  "trainDetectionSystem": "urn:ngsi-ld:TrainDetectionSystem:t1-tds",
  "tsiMagneticFields": true,
  "tsiPantographHead": "http://data.europa.eu/949/concepts/compliant-pantograph-heads/10",
  "tsiSwitchCrossing": true,
  "tsiTractionHarmonics": true,
  "usesGroup555": true,
  "vehicleTypesCompatibleTrafficLoad": [
    "urn:ngsi-ld:Document:doc1"
  ],
  "vehiclesCompatibleTrafficLoad": [
    "urn:ngsi-ld:Document:doc1"
  ],
  "verificationCCS": "2019/250-CCS-0001",
  "verificationENE": "2019/250-ENE-0001",
  "verificationINF": "2019/250-INF-0001",
  "voiceRadioCompatible": "http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/10",
  "wheelSetGauge": "http://data.europa.eu/949/concepts/nominal-track-gauges/30",
  "accelerationLevelCrossing": "urn:ngsi-ld:Document:doc1",
  "connectedTo": "urn:ngsi-ld:Track:t1",
  "etcsNationalPacket44Function": "http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/01",
  "etcsRestrictionsConditionsDoc": "urn:ngsi-ld:Document:doc1",
  "switchProtectControlWarning": true,
  "switchRadioSystem": true,
  "belongsTo": "urn:ngsi-ld:CommonCharacteristicsSubset:ccs1",
  "canonicalURI": "http://data.europa.eu/949/OperationalPoint/FR0000FICT",
  "exemptSpecialVehiclesFromATO": true,
  "exemptSpecialVehiclesFromETCS": true,
  "exemptSpecialVehiclesFromRMR": true,
  "hasPart": [
    "urn:ngsi-ld:InfrastructureElement:t1"
  ],
  "hashSource": "FR0000FICT",
  "inCountry": "http://data.europa.eu/949/concepts/in-country/FR",
  "infrastructureManager": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "isPartOf": [
    "urn:ngsi-ld:InfrastructureElement:t1"
  ],
  "netReference": "urn:ngsi-ld:NetBasicReference:npr1",
  "operatingLanguage": "http://publications.europa.eu/resource/authority/language/BUL",
  "parameterApplicability": "urn:ngsi-ld:ParameterApplicability:pa1",
  "primaryLocation": "urn:ngsi-ld:PrimaryLocation:fictburg-pl",
  "validity": "urn:ngsi-ld:TemporalFeature:tf1"
}
```

</details>

#### RunningTrack NGSI-v2 normalized Example

Here is an example of a RunningTrack in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RunningTrack:t1",
  "type": "RunningTrack",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "European Union Agency for Railways (ERA)"
  },
  "additionalBrakingInformationDocument": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "atoCommunicationSystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/ato-commsys/gsmr"
  },
  "atoGradeAutomation": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/ato-grades-automation/0"
  },
  "atoSystemVersion": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/ato-s-versions/0"
  },
  "automaticDroppingDeviceRequired": {
    "type": "Boolean",
    "value": true
  },
  "bigMetalMass": {
    "type": "Boolean",
    "value": true
  },
  "cantDeficiency": {
    "type": "Number",
    "value": 10
  },
  "cantDeficiencyBasicSSP": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/cant-deficiencies/100"
  },
  "compatibilityProcedureDocument": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "conditionsSwitchClassBSystems": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "conditionsSwitchTrainProtectionSystems": {
    "type": "Text",
    "value": "Standstill only, driver-initiated"
  },
  "contactLineSystem": {
    "type": "URL",
    "value": "urn:ngsi-ld:ContactLineSystem:t1-cls"
  },
  "contactStripMaterial": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/contact-strip-materials/10"
  },
  "contactStripMaterialMetallicContent": {
    "type": "Number",
    "value": 10
  },
  "dataRadioCompatible": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/radio-system-compatibilities-data/10"
  },
  "demonstrationENE": {
    "type": "Text",
    "value": "EC-ENE-2026-0001"
  },
  "demonstrationINF": {
    "type": "Text",
    "value": "EC-INF-2026-0001"
  },
  "distSignToPhaseEnd": {
    "type": "Number",
    "value": 10
  },
  "documentRestrictionPositionContactLineSeparation": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "documentRestrictionPowerConsumption": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "eddyCurrentBraking": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/eddy-current-braking/10"
  },
  "eddyCurrentBrakingConditionsDocument": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "errorCorrectionsOnboard": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/error-corrections/1021"
  },
  "errorCorrectionsOnboardExplanation": {
    "type": "Text",
    "value": "Error Corrections Onboard Explanation"
  },
  "etcs": {
    "type": "URL",
    "value": "urn:ngsi-ld:ETCS:t1-etcs"
  },
  "etcsDegradedSituation": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-situation/10"
  },
  "flangeLubeForbidden": {
    "type": "Boolean",
    "value": true
  },
  "freightCorridor": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/freight-corridor/10"
  },
  "gaugingCheckLocation": {
    "type": "Text",
    "value": "km 42+300"
  },
  "gaugingProfile": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gaugings/10"
  },
  "gaugingTransversalDocument": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "gprsForETCS": {
    "type": "Boolean",
    "value": true
  },
  "gprsImplementationArea": {
    "type": "Text",
    "value": "Whole network"
  },
  "gradientProfile": {
    "type": "Text",
    "value": "0/1000 to 42+300, then 12/1000 to 45+000"
  },
  "gsmRActiveMobiles": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gsmr-number-active-mobiles/10"
  },
  "gsmRAdditionalInfo": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "gsmRNoCoverage": {
    "type": "Boolean",
    "value": true
  },
  "gsmROptionalFunctions": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gsmr-optional-functions/10"
  },
  "gsmRVersion": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gsmr-versions/00"
  },
  "gsmrConstraintsOperateOnlyInCircuitSwitch": {
    "type": "Text",
    "value": "Gsmr Constraints Operate Only In Circuit Switch"
  },
  "gsmrForcedDeregistrationFunctionalNumber": {
    "type": "Boolean",
    "value": true
  },
  "gsmrNetworkCoverage": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gsmr-networks/10"
  },
  "hasAdditionalBrakingInformation": {
    "type": "Boolean",
    "value": true
  },
  "hasBallast": {
    "type": "Boolean",
    "value": true
  },
  "hasBridge": {
    "type": "Boolean",
    "value": true
  },
  "hasHotAxleBoxDetector": {
    "type": "Boolean",
    "value": true
  },
  "hasLevelCrossings": {
    "type": "Boolean",
    "value": true
  },
  "hasPhaseSeparation": {
    "type": "Boolean",
    "value": true
  },
  "hasSevereWeatherConditions": {
    "type": "Boolean",
    "value": true
  },
  "hasSystemSeparation": {
    "type": "Boolean",
    "value": true
  },
  "hasTSITrainDetection": {
    "type": "Boolean",
    "value": true
  },
  "highSpeedLoadModelCompliance": {
    "type": "Boolean",
    "value": true
  },
  "instructionsSwitchRadioSystems": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "isQuietRoute": {
    "type": "Boolean",
    "value": true
  },
  "legacyRadioSystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/legacy-radio-systems/01"
  },
  "lineCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/line-category/10"
  },
  "linesideDistanceIndication": {
    "type": "URL",
    "value": "urn:ngsi-ld:LinesideDistanceIndication:ldi1"
  },
  "localRulesOrRestrictions": {
    "type": "Boolean",
    "value": true
  },
  "localRulesOrRestrictionsDoc": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "magneticBraking": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/magnetic-braking/10"
  },
  "magneticBrakingConditionsDocument": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "maxPermittedTrainLength": {
    "type": "Number",
    "value": 400.0
  },
  "maximumAltitude": {
    "type": "Number",
    "value": 180.0
  },
  "maximumBrakingDistance": {
    "type": "Number",
    "value": 250
  },
  "maximumPermittedSpeed": {
    "type": "Number",
    "value": 160
  },
  "maximumTrainDeceleration": {
    "type": "Number",
    "value": 1.1
  },
  "minimumHorizontalRadius": {
    "type": "Number",
    "value": 600.0
  },
  "minimumWheelDiameter": {
    "type": "Number",
    "value": 760
  },
  "nationalLoadCapability": {
    "type": "Text",
    "value": "C3 (national classification)"
  },
  "otherCantDeficiencyBasicSSP": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/cant-deficiencies/100"
  },
  "otherPantographHead": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/other-pantograph-heads/10"
  },
  "otherTrainProtection": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/other-protection-control-warning/01"
  },
  "partOfTENT": {
    "type": "URL",
    "value": "urn:ngsi-ld:TENTCorridor:corridor-rhinerhone"
  },
  "permittedContactForce": {
    "type": "Text",
    "value": "120"
  },
  "profileNumberSemiTrailers": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/profile-num-semi-trailers/10"
  },
  "profileNumberSwapBodies": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/profile-num-swap-bodies/10"
  },
  "protectionLegacySystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00"
  },
  "publicNetworkRoaming": {
    "type": "Boolean",
    "value": true
  },
  "publicNetworkRoamingDetails": {
    "type": "Text",
    "value": "Public Network Roaming Details"
  },
  "radioNetworkId": {
    "type": "Text",
    "value": "20801"
  },
  "railInclination": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/rail-inclinations/0"
  },
  "redLightsRequired": {
    "type": "Boolean",
    "value": true
  },
  "safeConsistLengthInformationNecessary": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/safe-consist-length/00"
  },
  "specificInformation": {
    "type": "Text",
    "value": "No specific local operating information beyond standard rules."
  },
  "standardCombinedTransportContainers": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/standard-combined-transport-containers/00"
  },
  "standardCombinedTransportRollerUnits": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/00"
  },
  "structureCheckLocation": {
    "type": "Number",
    "value": 42.3
  },
  "temperatureRange": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/temperature-ranges/10"
  },
  "tenClassification": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/ten-classifications/10"
  },
  "trackDirection": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/track-running-directions/10"
  },
  "trackId": {
    "type": "Text",
    "value": "1"
  },
  "trackLoadCapability": {
    "type": "StructuredValue",
    "value": {
      "loadCapabilityLineCategory": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
      "loadCapabilitySpeed": 160
    }
  },
  "trackPhaseInfo": {
    "type": "StructuredValue",
    "value": {
      "phaseInfoDistanceType": "MIN",
      "phaseInfoKm": 10.0,
      "phaseInfoLength": 400,
      "phaseInfoPantographLowered": true,
      "phaseInfoSwitchOffBreaker": true
    }
  },
  "trackRaisedPantographsDistanceAndSpeed": {
    "type": "StructuredValue",
    "value": {
      "raisedPantographsDistance": 250,
      "raisedPantographsNumber": 2,
      "raisedPantographsSpeed": 160
    }
  },
  "trackSystemSeparationInfo": {
    "type": "StructuredValue",
    "value": {
      "systemSeparationInfoKm": 10.0,
      "systemSeparationInfoLength": 400,
      "systemSeparationInfoPantographLowered": true,
      "systemSeparationInfoSwitchOffBreaker": true
    }
  },
  "tracksideHabd": {
    "type": "URL",
    "value": "urn:ngsi-ld:HABD:habd1"
  },
  "trainDetectionSystem": {
    "type": "URL",
    "value": "urn:ngsi-ld:TrainDetectionSystem:t1-tds"
  },
  "tsiMagneticFields": {
    "type": "Boolean",
    "value": true
  },
  "tsiPantographHead": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/compliant-pantograph-heads/10"
  },
  "tsiSwitchCrossing": {
    "type": "Boolean",
    "value": true
  },
  "tsiTractionHarmonics": {
    "type": "Boolean",
    "value": true
  },
  "usesGroup555": {
    "type": "Boolean",
    "value": true
  },
  "vehicleTypesCompatibleTrafficLoad": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Document:doc1"
    ]
  },
  "vehiclesCompatibleTrafficLoad": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Document:doc1"
    ]
  },
  "verificationCCS": {
    "type": "Text",
    "value": "2019/250-CCS-0001"
  },
  "verificationENE": {
    "type": "Text",
    "value": "2019/250-ENE-0001"
  },
  "verificationINF": {
    "type": "Text",
    "value": "2019/250-INF-0001"
  },
  "voiceRadioCompatible": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/10"
  },
  "wheelSetGauge": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/nominal-track-gauges/30"
  },
  "accelerationLevelCrossing": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "connectedTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:Track:t1"
  },
  "etcsNationalPacket44Function": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/01"
  },
  "etcsRestrictionsConditionsDoc": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "switchProtectControlWarning": {
    "type": "Boolean",
    "value": true
  },
  "switchRadioSystem": {
    "type": "Boolean",
    "value": true
  },
  "belongsTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:CommonCharacteristicsSubset:ccs1"
  },
  "canonicalURI": {
    "type": "URL",
    "value": "http://data.europa.eu/949/OperationalPoint/FR0000FICT"
  },
  "exemptSpecialVehiclesFromATO": {
    "type": "Boolean",
    "value": true
  },
  "exemptSpecialVehiclesFromETCS": {
    "type": "Boolean",
    "value": true
  },
  "exemptSpecialVehiclesFromRMR": {
    "type": "Boolean",
    "value": true
  },
  "hasPart": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:InfrastructureElement:t1"
    ]
  },
  "hashSource": {
    "type": "Text",
    "value": "FR0000FICT"
  },
  "inCountry": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/in-country/FR"
  },
  "infrastructureManager": {
    "type": "URL",
    "value": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "isPartOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:InfrastructureElement:t1"
    ]
  },
  "netReference": {
    "type": "URL",
    "value": "urn:ngsi-ld:NetBasicReference:npr1"
  },
  "operatingLanguage": {
    "type": "URL",
    "value": "http://publications.europa.eu/resource/authority/language/BUL"
  },
  "parameterApplicability": {
    "type": "URL",
    "value": "urn:ngsi-ld:ParameterApplicability:pa1"
  },
  "primaryLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:PrimaryLocation:fictburg-pl"
  },
  "validity": {
    "type": "URL",
    "value": "urn:ngsi-ld:TemporalFeature:tf1"
  }
}
```

</details>

#### RunningTrack NGSI-LD key-values Example

Here is an example of a RunningTrack in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RunningTrack:t1",
  "type": "RunningTrack",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "additionalBrakingInformationDocument": "urn:ngsi-ld:Document:doc1",
  "atoCommunicationSystem": "http://data.europa.eu/949/concepts/ato-commsys/gsmr",
  "atoGradeAutomation": "http://data.europa.eu/949/concepts/ato-grades-automation/0",
  "atoSystemVersion": "http://data.europa.eu/949/concepts/ato-s-versions/0",
  "automaticDroppingDeviceRequired": true,
  "bigMetalMass": true,
  "cantDeficiency": 10,
  "cantDeficiencyBasicSSP": "http://data.europa.eu/949/concepts/cant-deficiencies/100",
  "compatibilityProcedureDocument": "urn:ngsi-ld:Document:doc1",
  "conditionsSwitchClassBSystems": "urn:ngsi-ld:Document:doc1",
  "conditionsSwitchTrainProtectionSystems": "Standstill only, driver-initiated",
  "contactLineSystem": "urn:ngsi-ld:ContactLineSystem:t1-cls",
  "contactStripMaterial": "http://data.europa.eu/949/concepts/contact-strip-materials/10",
  "contactStripMaterialMetallicContent": 10,
  "dataRadioCompatible": "http://data.europa.eu/949/concepts/radio-system-compatibilities-data/10",
  "demonstrationENE": "EC-ENE-2026-0001",
  "demonstrationINF": "EC-INF-2026-0001",
  "distSignToPhaseEnd": 10,
  "documentRestrictionPositionContactLineSeparation": "urn:ngsi-ld:Document:doc1",
  "documentRestrictionPowerConsumption": "urn:ngsi-ld:Document:doc1",
  "eddyCurrentBraking": "http://data.europa.eu/949/concepts/eddy-current-braking/10",
  "eddyCurrentBrakingConditionsDocument": "urn:ngsi-ld:Document:doc1",
  "errorCorrectionsOnboard": "http://data.europa.eu/949/concepts/error-corrections/1021",
  "errorCorrectionsOnboardExplanation": "Error Corrections Onboard Explanation",
  "etcs": "urn:ngsi-ld:ETCS:t1-etcs",
  "etcsDegradedSituation": "http://data.europa.eu/949/concepts/etcs-situation/10",
  "flangeLubeForbidden": true,
  "freightCorridor": "http://data.europa.eu/949/concepts/freight-corridor/10",
  "gaugingCheckLocation": "km 42+300",
  "gaugingProfile": "http://data.europa.eu/949/concepts/gaugings/10",
  "gaugingTransversalDocument": "urn:ngsi-ld:Document:doc1",
  "gprsForETCS": true,
  "gprsImplementationArea": "Whole network",
  "gradientProfile": "0/1000 to 42+300, then 12/1000 to 45+000",
  "gsmRActiveMobiles": "http://data.europa.eu/949/concepts/gsmr-number-active-mobiles/10",
  "gsmRAdditionalInfo": "urn:ngsi-ld:Document:doc1",
  "gsmRNoCoverage": true,
  "gsmROptionalFunctions": "http://data.europa.eu/949/concepts/gsmr-optional-functions/10",
  "gsmRVersion": "http://data.europa.eu/949/concepts/gsmr-versions/00",
  "gsmrConstraintsOperateOnlyInCircuitSwitch": "Gsmr Constraints Operate Only In Circuit Switch",
  "gsmrForcedDeregistrationFunctionalNumber": true,
  "gsmrNetworkCoverage": "http://data.europa.eu/949/concepts/gsmr-networks/10",
  "hasAdditionalBrakingInformation": true,
  "hasBallast": true,
  "hasBridge": true,
  "hasHotAxleBoxDetector": true,
  "hasLevelCrossings": true,
  "hasPhaseSeparation": true,
  "hasSevereWeatherConditions": true,
  "hasSystemSeparation": true,
  "hasTSITrainDetection": true,
  "highSpeedLoadModelCompliance": true,
  "instructionsSwitchRadioSystems": "urn:ngsi-ld:Document:doc1",
  "isQuietRoute": true,
  "legacyRadioSystem": "http://data.europa.eu/949/concepts/legacy-radio-systems/01",
  "lineCategory": "http://data.europa.eu/949/concepts/line-category/10",
  "linesideDistanceIndication": "urn:ngsi-ld:LinesideDistanceIndication:ldi1",
  "localRulesOrRestrictions": true,
  "localRulesOrRestrictionsDoc": "urn:ngsi-ld:Document:doc1",
  "magneticBraking": "http://data.europa.eu/949/concepts/magnetic-braking/10",
  "magneticBrakingConditionsDocument": "urn:ngsi-ld:Document:doc1",
  "maxPermittedTrainLength": 400.0,
  "maximumAltitude": 180.0,
  "maximumBrakingDistance": 250,
  "maximumPermittedSpeed": 160,
  "maximumTrainDeceleration": 1.1,
  "minimumHorizontalRadius": 600.0,
  "minimumWheelDiameter": 760,
  "nationalLoadCapability": "C3 (national classification)",
  "otherCantDeficiencyBasicSSP": "http://data.europa.eu/949/concepts/cant-deficiencies/100",
  "otherPantographHead": "http://data.europa.eu/949/concepts/other-pantograph-heads/10",
  "otherTrainProtection": "http://data.europa.eu/949/concepts/other-protection-control-warning/01",
  "partOfTENT": "urn:ngsi-ld:TENTCorridor:corridor-rhinerhone",
  "permittedContactForce": "120",
  "profileNumberSemiTrailers": "http://data.europa.eu/949/concepts/profile-num-semi-trailers/10",
  "profileNumberSwapBodies": "http://data.europa.eu/949/concepts/profile-num-swap-bodies/10",
  "protectionLegacySystem": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00",
  "publicNetworkRoaming": true,
  "publicNetworkRoamingDetails": "Public Network Roaming Details",
  "radioNetworkId": "20801",
  "railInclination": "http://data.europa.eu/949/concepts/rail-inclinations/0",
  "redLightsRequired": true,
  "safeConsistLengthInformationNecessary": "http://data.europa.eu/949/concepts/safe-consist-length/00",
  "specificInformation": "No specific local operating information beyond standard rules.",
  "standardCombinedTransportContainers": "http://data.europa.eu/949/concepts/standard-combined-transport-containers/00",
  "standardCombinedTransportRollerUnits": "http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/00",
  "structureCheckLocation": 42.3,
  "temperatureRange": "http://data.europa.eu/949/concepts/temperature-ranges/10",
  "tenClassification": "http://data.europa.eu/949/concepts/ten-classifications/10",
  "trackDirection": "http://data.europa.eu/949/concepts/track-running-directions/10",
  "trackId": "1",
  "trackLoadCapability": {
    "loadCapabilityLineCategory": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
    "loadCapabilitySpeed": 160
  },
  "trackPhaseInfo": {
    "phaseInfoDistanceType": "MIN",
    "phaseInfoKm": 10.0,
    "phaseInfoLength": 400,
    "phaseInfoPantographLowered": true,
    "phaseInfoSwitchOffBreaker": true
  },
  "trackRaisedPantographsDistanceAndSpeed": {
    "raisedPantographsDistance": 250,
    "raisedPantographsNumber": 2,
    "raisedPantographsSpeed": 160
  },
  "trackSystemSeparationInfo": {
    "systemSeparationInfoKm": 10.0,
    "systemSeparationInfoLength": 400,
    "systemSeparationInfoPantographLowered": true,
    "systemSeparationInfoSwitchOffBreaker": true
  },
  "tracksideHabd": "urn:ngsi-ld:HABD:habd1",
  "trainDetectionSystem": "urn:ngsi-ld:TrainDetectionSystem:t1-tds",
  "tsiMagneticFields": true,
  "tsiPantographHead": "http://data.europa.eu/949/concepts/compliant-pantograph-heads/10",
  "tsiSwitchCrossing": true,
  "tsiTractionHarmonics": true,
  "usesGroup555": true,
  "vehicleTypesCompatibleTrafficLoad": [
    "urn:ngsi-ld:Document:doc1"
  ],
  "vehiclesCompatibleTrafficLoad": [
    "urn:ngsi-ld:Document:doc1"
  ],
  "verificationCCS": "2019/250-CCS-0001",
  "verificationENE": "2019/250-ENE-0001",
  "verificationINF": "2019/250-INF-0001",
  "voiceRadioCompatible": "http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/10",
  "wheelSetGauge": "http://data.europa.eu/949/concepts/nominal-track-gauges/30",
  "accelerationLevelCrossing": "urn:ngsi-ld:Document:doc1",
  "connectedTo": "urn:ngsi-ld:Track:t1",
  "etcsNationalPacket44Function": "http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/01",
  "etcsRestrictionsConditionsDoc": "urn:ngsi-ld:Document:doc1",
  "switchProtectControlWarning": true,
  "switchRadioSystem": true,
  "belongsTo": "urn:ngsi-ld:CommonCharacteristicsSubset:ccs1",
  "canonicalURI": "http://data.europa.eu/949/OperationalPoint/FR0000FICT",
  "exemptSpecialVehiclesFromATO": true,
  "exemptSpecialVehiclesFromETCS": true,
  "exemptSpecialVehiclesFromRMR": true,
  "hasPart": [
    "urn:ngsi-ld:InfrastructureElement:t1"
  ],
  "hashSource": "FR0000FICT",
  "inCountry": "http://data.europa.eu/949/concepts/in-country/FR",
  "infrastructureManager": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "isPartOf": [
    "urn:ngsi-ld:InfrastructureElement:t1"
  ],
  "netReference": "urn:ngsi-ld:NetBasicReference:npr1",
  "operatingLanguage": "http://publications.europa.eu/resource/authority/language/BUL",
  "parameterApplicability": "urn:ngsi-ld:ParameterApplicability:pa1",
  "primaryLocation": "urn:ngsi-ld:PrimaryLocation:fictburg-pl",
  "validity": "urn:ngsi-ld:TemporalFeature:tf1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/RunningTrack/context.jsonld"
  ]
}
```

</details>

#### RunningTrack NGSI-LD normalized Example

Here is an example of a RunningTrack in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RunningTrack:t1",
  "type": "RunningTrack",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "European Union Agency for Railways (ERA)"
  },
  "additionalBrakingInformationDocument": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "atoCommunicationSystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/ato-commsys/gsmr"
  },
  "atoGradeAutomation": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/ato-grades-automation/0"
  },
  "atoSystemVersion": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/ato-s-versions/0"
  },
  "automaticDroppingDeviceRequired": {
    "type": "Property",
    "value": true
  },
  "bigMetalMass": {
    "type": "Property",
    "value": true
  },
  "cantDeficiency": {
    "type": "Property",
    "value": 10
  },
  "cantDeficiencyBasicSSP": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/cant-deficiencies/100"
  },
  "compatibilityProcedureDocument": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "conditionsSwitchClassBSystems": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "conditionsSwitchTrainProtectionSystems": {
    "type": "Property",
    "value": "Standstill only, driver-initiated"
  },
  "contactLineSystem": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ContactLineSystem:t1-cls"
  },
  "contactStripMaterial": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/contact-strip-materials/10"
  },
  "contactStripMaterialMetallicContent": {
    "type": "Property",
    "value": 10
  },
  "dataRadioCompatible": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/radio-system-compatibilities-data/10"
  },
  "demonstrationENE": {
    "type": "Property",
    "value": "EC-ENE-2026-0001"
  },
  "demonstrationINF": {
    "type": "Property",
    "value": "EC-INF-2026-0001"
  },
  "distSignToPhaseEnd": {
    "type": "Property",
    "value": 10
  },
  "documentRestrictionPositionContactLineSeparation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "documentRestrictionPowerConsumption": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "eddyCurrentBraking": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/eddy-current-braking/10"
  },
  "eddyCurrentBrakingConditionsDocument": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "errorCorrectionsOnboard": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/error-corrections/1021"
  },
  "errorCorrectionsOnboardExplanation": {
    "type": "Property",
    "value": "Error Corrections Onboard Explanation"
  },
  "etcs": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ETCS:t1-etcs"
  },
  "etcsDegradedSituation": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-situation/10"
  },
  "flangeLubeForbidden": {
    "type": "Property",
    "value": true
  },
  "freightCorridor": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/freight-corridor/10"
  },
  "gaugingCheckLocation": {
    "type": "Property",
    "value": "km 42+300"
  },
  "gaugingProfile": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gaugings/10"
  },
  "gaugingTransversalDocument": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "gprsForETCS": {
    "type": "Property",
    "value": true
  },
  "gprsImplementationArea": {
    "type": "Property",
    "value": "Whole network"
  },
  "gradientProfile": {
    "type": "Property",
    "value": "0/1000 to 42+300, then 12/1000 to 45+000"
  },
  "gsmRActiveMobiles": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gsmr-number-active-mobiles/10"
  },
  "gsmRAdditionalInfo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "gsmRNoCoverage": {
    "type": "Property",
    "value": true
  },
  "gsmROptionalFunctions": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gsmr-optional-functions/10"
  },
  "gsmRVersion": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gsmr-versions/00"
  },
  "gsmrConstraintsOperateOnlyInCircuitSwitch": {
    "type": "Property",
    "value": "Gsmr Constraints Operate Only In Circuit Switch"
  },
  "gsmrForcedDeregistrationFunctionalNumber": {
    "type": "Property",
    "value": true
  },
  "gsmrNetworkCoverage": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gsmr-networks/10"
  },
  "hasAdditionalBrakingInformation": {
    "type": "Property",
    "value": true
  },
  "hasBallast": {
    "type": "Property",
    "value": true
  },
  "hasBridge": {
    "type": "Property",
    "value": true
  },
  "hasHotAxleBoxDetector": {
    "type": "Property",
    "value": true
  },
  "hasLevelCrossings": {
    "type": "Property",
    "value": true
  },
  "hasPhaseSeparation": {
    "type": "Property",
    "value": true
  },
  "hasSevereWeatherConditions": {
    "type": "Property",
    "value": true
  },
  "hasSystemSeparation": {
    "type": "Property",
    "value": true
  },
  "hasTSITrainDetection": {
    "type": "Property",
    "value": true
  },
  "highSpeedLoadModelCompliance": {
    "type": "Property",
    "value": true
  },
  "instructionsSwitchRadioSystems": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "isQuietRoute": {
    "type": "Property",
    "value": true
  },
  "legacyRadioSystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/legacy-radio-systems/01"
  },
  "lineCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/line-category/10"
  },
  "linesideDistanceIndication": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LinesideDistanceIndication:ldi1"
  },
  "localRulesOrRestrictions": {
    "type": "Property",
    "value": true
  },
  "localRulesOrRestrictionsDoc": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "magneticBraking": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/magnetic-braking/10"
  },
  "magneticBrakingConditionsDocument": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "maxPermittedTrainLength": {
    "type": "Property",
    "value": 400.0
  },
  "maximumAltitude": {
    "type": "Property",
    "value": 180.0
  },
  "maximumBrakingDistance": {
    "type": "Property",
    "value": 250
  },
  "maximumPermittedSpeed": {
    "type": "Property",
    "value": 160
  },
  "maximumTrainDeceleration": {
    "type": "Property",
    "value": 1.1
  },
  "minimumHorizontalRadius": {
    "type": "Property",
    "value": 600.0
  },
  "minimumWheelDiameter": {
    "type": "Property",
    "value": 760
  },
  "nationalLoadCapability": {
    "type": "Property",
    "value": "C3 (national classification)"
  },
  "otherCantDeficiencyBasicSSP": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/cant-deficiencies/100"
  },
  "otherPantographHead": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/other-pantograph-heads/10"
  },
  "otherTrainProtection": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/other-protection-control-warning/01"
  },
  "partOfTENT": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TENTCorridor:corridor-rhinerhone"
  },
  "permittedContactForce": {
    "type": "Property",
    "value": "120"
  },
  "profileNumberSemiTrailers": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/profile-num-semi-trailers/10"
  },
  "profileNumberSwapBodies": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/profile-num-swap-bodies/10"
  },
  "protectionLegacySystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00"
  },
  "publicNetworkRoaming": {
    "type": "Property",
    "value": true
  },
  "publicNetworkRoamingDetails": {
    "type": "Property",
    "value": "Public Network Roaming Details"
  },
  "radioNetworkId": {
    "type": "Property",
    "value": "20801"
  },
  "railInclination": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/rail-inclinations/0"
  },
  "redLightsRequired": {
    "type": "Property",
    "value": true
  },
  "safeConsistLengthInformationNecessary": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/safe-consist-length/00"
  },
  "specificInformation": {
    "type": "Property",
    "value": "No specific local operating information beyond standard rules."
  },
  "standardCombinedTransportContainers": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/standard-combined-transport-containers/00"
  },
  "standardCombinedTransportRollerUnits": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/standard-combined-transport-roller-units/00"
  },
  "structureCheckLocation": {
    "type": "Property",
    "value": 42.3
  },
  "temperatureRange": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/temperature-ranges/10"
  },
  "tenClassification": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/ten-classifications/10"
  },
  "trackDirection": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/track-running-directions/10"
  },
  "trackId": {
    "type": "Property",
    "value": "1"
  },
  "trackLoadCapability": {
    "type": "Property",
    "value": {
      "loadCapabilityLineCategory": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
      "loadCapabilitySpeed": 160
    }
  },
  "trackPhaseInfo": {
    "type": "Property",
    "value": {
      "phaseInfoDistanceType": "MIN",
      "phaseInfoKm": 10.0,
      "phaseInfoLength": 400,
      "phaseInfoPantographLowered": true,
      "phaseInfoSwitchOffBreaker": true
    }
  },
  "trackRaisedPantographsDistanceAndSpeed": {
    "type": "Property",
    "value": {
      "raisedPantographsDistance": 250,
      "raisedPantographsNumber": 2,
      "raisedPantographsSpeed": 160
    }
  },
  "trackSystemSeparationInfo": {
    "type": "Property",
    "value": {
      "systemSeparationInfoKm": 10.0,
      "systemSeparationInfoLength": 400,
      "systemSeparationInfoPantographLowered": true,
      "systemSeparationInfoSwitchOffBreaker": true
    }
  },
  "tracksideHabd": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:HABD:habd1"
  },
  "trainDetectionSystem": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TrainDetectionSystem:t1-tds"
  },
  "tsiMagneticFields": {
    "type": "Property",
    "value": true
  },
  "tsiPantographHead": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/compliant-pantograph-heads/10"
  },
  "tsiSwitchCrossing": {
    "type": "Property",
    "value": true
  },
  "tsiTractionHarmonics": {
    "type": "Property",
    "value": true
  },
  "usesGroup555": {
    "type": "Property",
    "value": true
  },
  "vehicleTypesCompatibleTrafficLoad": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Document:doc1"
    ]
  },
  "vehiclesCompatibleTrafficLoad": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Document:doc1"
    ]
  },
  "verificationCCS": {
    "type": "Property",
    "value": "2019/250-CCS-0001"
  },
  "verificationENE": {
    "type": "Property",
    "value": "2019/250-ENE-0001"
  },
  "verificationINF": {
    "type": "Property",
    "value": "2019/250-INF-0001"
  },
  "voiceRadioCompatible": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/10"
  },
  "wheelSetGauge": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/nominal-track-gauges/30"
  },
  "accelerationLevelCrossing": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "connectedTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Track:t1"
  },
  "etcsNationalPacket44Function": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/01"
  },
  "etcsRestrictionsConditionsDoc": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "switchProtectControlWarning": {
    "type": "Property",
    "value": true
  },
  "switchRadioSystem": {
    "type": "Property",
    "value": true
  },
  "belongsTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CommonCharacteristicsSubset:ccs1"
  },
  "canonicalURI": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/OperationalPoint/FR0000FICT"
  },
  "exemptSpecialVehiclesFromATO": {
    "type": "Property",
    "value": true
  },
  "exemptSpecialVehiclesFromETCS": {
    "type": "Property",
    "value": true
  },
  "exemptSpecialVehiclesFromRMR": {
    "type": "Property",
    "value": true
  },
  "hasPart": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:InfrastructureElement:t1"
    ]
  },
  "hashSource": {
    "type": "Property",
    "value": "FR0000FICT"
  },
  "inCountry": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/in-country/FR"
  },
  "infrastructureManager": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "isPartOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:InfrastructureElement:t1"
    ]
  },
  "netReference": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NetBasicReference:npr1"
  },
  "operatingLanguage": {
    "type": "Relationship",
    "object": "http://publications.europa.eu/resource/authority/language/BUL"
  },
  "parameterApplicability": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ParameterApplicability:pa1"
  },
  "primaryLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PrimaryLocation:fictburg-pl"
  },
  "validity": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TemporalFeature:tf1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/RunningTrack/context.jsonld"
  ]
}
```

</details>
<!-- /80-Examples -->

<!-- 90-FooterNotes -->
<!-- /90-FooterNotes -->

<!-- 95-Units -->
See [FAQ 10](https://smartdatamodels.org/index.php/faqs/) to get an answer on how to deal with magnitude units
<!-- /95-Units -->

<!-- 97-LastFooter -->
---
[Smart Data Models](https://smartdatamodels.org) +++ [Contribution Manual](https://bit.ly/contribution_manual) +++ [About](https://bit.ly/Introduction_SDM)
<!-- /97-LastFooter -->
