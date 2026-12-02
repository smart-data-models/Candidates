<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleType
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle Type (era:VehicleType's own definition, verbatim, in the source ontology): A vehicle type that has been authorized to operate on the EU railway infrastructure. Type means a vehicle type defining the basic design characteristics of the vehicle as covered by a type or design examination certificate described in the relevant verification module. Basic design characteristics means the parameters that are used to identify the vehicle type as specified in the issued vehicle type authorisation and recorded in the European Register of Authorised Vehicle Types ('ERATV'). The above mentioned certificate should be documented using era:certificate.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleType'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `alternativeTypeName[string]`: Alternative name of a vehicle type. For the type name, use `rdfs:label`.
- `altitudeRange[string]`: Altitude range A1, A2 or A&lt;integer&gt; (integer era:altitudeRangeDetail).
- `altitudeRangeDetail[integer]`: Altitude range value for 'X' if value 'AX' is selected in altitude range.
- `assessedCantDeficiency[integer]`: Cant deficiency (maximum uncompensated lateral acceleration) for which the vehicle has been assessed. For dual gauge vehicles values for each gauge have to be indicated.
- `atoCommunicationSystem[uri]`: Supported ATO communication systems from trackside. (RINF/ERATV register parameter index: 1.1.1.3.13.3, 1.2.1.1.10.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ATO Communication System' SKOS concept scheme (http://data.europa.eu/949/concepts/ato-commsys/ATOCommSystem), 2 concepts, enumerated below from era-skos.
- `atoOnBoardImplementation[string]`: ATO on-board implementation.
- `atoSystemVersion[uri]`: ATO system version according to the specification referenced in TSI CCS 2023/1695 (RINF/ERATV register parameter index: 1.1.1.3.13.2, 1.2.1.1.10.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ATO System Versions' SKOS concept scheme (http://data.europa.eu/949/concepts/ato-s-versions/ATOSystemVersions), 2 concepts, enumerated below from era-skos.
- `axleBearingConditionMonitoring[uri]`: Axle bearing condition monitoring. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Axle Bearing Condition Monitoring' SKOS concept scheme (http://data.europa.eu/949/concepts/axle-monitoring/AxleBearingMonitoring), 4 concepts, enumerated below from era-skos.
- `axleSpacing[string]`: Position of the axles along the unit. a: Distance between axles; b: Distance from end axle to the end of the nearest coupling plane; c: distance between two inside axles.
- `axleSpacingDistance[object]`: Position of the axles along the unit. a: Distance between axles; b: Distance from end axle to the end of the nearest coupling plane; c: distance between two inside axles. Embeds era:AxleSpacing (source 'stub' value class, not separately identified).
  - `axleSpacingDistanceA[number]`: Position of the axles along the unit: a: Distance between axles
  - `axleSpacingDistanceB[number]`: Position of the axles along the unit: b: Distance from end axle to the end of the nearest coupling plane
  - `axleSpacingDistanceC[number]`: Position of the axles along the unit: c: distance between two inside axles.
  - `axleSpacingExplanation[string]`: Explanation of the values for a, b and c
- `boardingAids[string]`: Description of any integrated boarding aids (if provided).
- `brakeWeightPercentage[string]`: Brake weight percentage (lambda) or Braked mass.
- `certificate[uri]`: For this Vehicle Type (and its underlying authorisation cases), - the type or design examination certificate (`era:CertificationLevelDocument`) described in the relevant verification module as issued by Notified Bodies, supporting the EC Declaration(s) of Verification for the subsystems in scope of the type's authorisation by an authorizing entity. - a National certificate reference (`vpa:EvidenceDocument`) Use only if no link can be made with the underlying authorisation and its presented certificates. Target type (EvidenceDocument) is not published as its own SDM model yet.
- `compatibleWithLineCategory[uri]`: Indicates the EN line categories with which a vehicle type is compatible. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Line Categories' SKOS concept scheme (http://data.europa.eu/949/concepts/line-category/LineCategories), 14 concepts, enumerated below from era-skos.
- `configDependentParameter[uri]`: This property is used to link a vehicle type with a configuration parameter set, which is a group of parameters which depend on a VehicleTypeConfiguration.
- `dangerousGoodsTankCode[string]`: Dangerous goods for which the vehicle is suitable (tank code).
- `dataGSMRNetwork[uri]`: Data SIM Card GSM-R Home Network. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'GSM-R Networks' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-networks/GSMRNetworks), 40 concepts, enumerated below from era-skos.
- `dataRadioCompatible[uri]`: Radio requirements used for demonstrating technical compatibility data. (RINF/ERATV register parameter index: 1.1.1.3.3.10, 1.2.1.1.2.10) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Radio System Compatibilities Data' SKOS concept scheme (http://data.europa.eu/949/concepts/radio-system-compatibilities-data/RadioSystemCompatibilitiesData), 37 concepts, enumerated below from era-skos.
- `designMassExceptionalPayload[integer]`: Design mass under exceptional payload.
- `designMassNormalPayload[integer]`: Design mass under normal payload.
- `designMassWorkingOrder[integer]`: Design mass in working order.
- `drivingCabs[integer]`: Number of driving cabs. For vehicle types without driving cabs, this property should not be used, or the number of driving cabs is to be set to zero (0).
- `endCouplingType[uri]`: Type of end coupling (indicating tensile and compressive forces). Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'End Coupling Type' SKOS concept scheme (http://data.europa.eu/949/concepts/end-coupling-type/EndCouplingType), 76 concepts, enumerated below from era-skos.
- `energySupplySystem[uri]`: Indication of the traction supply system (nominal voltage and frequency). (RINF/ERATV register parameter index: 1.1.1.2.2.1.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Energy Supply Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/energy-supply-systems/EnergySupplySystems), 19 concepts, enumerated below from era-skos.
- `etcsBaseline[uri]`: ETCS baseline installed lineside. (RINF/ERATV register parameter index: 1.1.1.3.2.2, 1.2.1.1.1.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Baselines' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-baselines/ETCSBaselines), 7 concepts, enumerated below from era-skos.
- `etcsBaselineCompatibility[uri]`: If the ETCS Baseline.Version is not fully compatible, it shall be indicated (use era:etcsBaselineIncompleteCompatibility for textual). Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `etcsDataCommApp[string]`: Data communication application for ETCS implementation.
- `etcsEquipmentOnBoardLevel[uri]`: ETCS equipment on-board and its level. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Equipment Levels' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/ETCSEquipmentLevels), 17 concepts, enumerated below from era-skos.
- `etcsInfill[uri]`: Information about installed trackside equipment capable to transmit infill information by loop or Global System for Mobile communications for Railways (GSM-R) for level 1 installations. (RINF/ERATV register parameter index: 1.1.1.3.2.4, 1.2.1.1.1.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Infills' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-infills/ETCSInfills), 4 concepts, enumerated below from era-skos.
- `etcsNationalApplications[string]`: ETCS national applications implemented (NID_XUSER of Packet 44).
- `etcsOnBoardImplementation[string]`: ETCS on-board implementation.
- `etcsOnboardSystemVersions[uri]`: Envelope of legally operated ETCS system versions Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS M Versions' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-m-versions/ETCSMVersions), 8 concepts, enumerated below from era-skos.
- `etcsSystemCompatibility[uri]`: ETCS requirements used for demonstrating technical compatibility. (RINF/ERATV register parameter index: 1.1.1.3.2.9, 1.2.1.1.1.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS System Compatibilities' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-system-compatibilities/ETCSSystemCompatibilities), 146 concepts, enumerated below from era-skos.
- `fireSafetyCategory[uri]`: Fire safety category for tunnels. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Rolling Stock Fire Categories' SKOS concept scheme (http://data.europa.eu/949/concepts/rolling-stock-fire/Categories), 9 concepts, enumerated below from era-skos.
- `fixedSeats[string]`: Number of fixed seats (min to max number).
- `gaugingProfile[uri]`: Gauges as defined in European standard or other local gauges, including lower or upper part. (RINF/ERATV register parameter index: 1.1.1.1.3.1.1, 1.2.1.0.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Gauging Profiles' SKOS concept scheme (http://data.europa.eu/949/concepts/gaugings/GaugingProfiles), 101 concepts, enumerated below from era-skos.
- `gsmRRadioDataCommunication[uri]`: GSM-R Radio Data communication on board and its Baseline. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'GSM-R Radio Data Communications' SKOS concept scheme (http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/GSMRRadioDataCommunications), 14 concepts, enumerated below from era-skos.
- `gsmRSetsInDrivingCab[integer]`: Number of GSM-R mobile sets in driving cab for data transmission.
- `gsmRVersion[uri]`: GSM-R functional requirements specification (FRS) and system requirements specification (SRS) in accordance with the specification respectively referenced in Appendix A-1, index [E] and index [F], version number or baseline installed. (RINF/ERATV register parameter index: 1.1.1.3.3.1, 1.2.1.1.2.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'GSM-R Versions' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-versions/GSMRVersions), 13 concepts, enumerated below from era-skos.
- `hasBrakingPerformance[object]`: Braking performance of a vehicle type (configuration). Embeds era:BrakingPerformance (source 'stub' value class, not separately identified).
  - `serviceBrakingProfile[uri]`: Service Brake: Stopping distance and deceleration profile for specific load condition at design maximum speed.
  - `withBrakedMass[number]`: Braked mass.
  - `withBrakedMassPercentage[number]`: Braked mass percentage (lambda).
- `hasCantDefficiencyCompensation[boolean]`: Vehicle equipped with a cant deficiency compensation system (tilting vehicle).
- `hasCantDeficiencyCompensation[boolean]`: Vehicle equipped with a cant deficiency compensation system (tilting vehicle).
- `hasCurrentLimitation[boolean]`: Electric units equipped with power or current limitation function.
- `hasEddyCurrentBrake[boolean]`: Eddy current track brake fitted. New property defined to distinguish it from eddyCurrentBraking which is a RINF SKOS property.
- `hasEddyCurrentBrakePrevention[boolean]`: Possibility of preventing the use of the eddy current track brake (only if fitted with eddy current brake)
- `hasFerromagneticWheelMaterial[boolean]`: Wheel material is ferromagnetic.
- `hasFlangeLubrication[boolean]`: Indicates if the vehicle type is fitted for flange lubrication.
- `hasLubricationDevicePrevention[boolean]`: Possibility of preventing the use of the lubrication device (only if fitted with flange lubrication).
- `hasMagneticBrake[boolean]`: Magnetic track brake fitted. New property defined to distinguish it from magneticBraking which is a RINF SKOS property.
- `hasMagneticBrakePrevention[boolean]`: Possibility of preventing the use of the magnetic track brake (only if fitted with magnetic brake)
- `hasMandatoryParkingBrake[boolean]`: All vehicles of this type must be equipped with a parking brake (parking brake mandatory for vehicles of this type).
- `hasOnboardDerailmentFunction[boolean]`: Presence of derailment prevention and detection function.
- `hasParkingBrake[boolean]`: Indicates if a vehicle type (configuration) has a parking brake.
- `hasRegenerativeBrake[boolean]`: Indication whether regenerative braking is permitted or not.
- `hasRegenerativeBrakePrevention[boolean]`: Possibility of preventing the use of the regenerative brake (only if fitted with regenerative brake).
- `hasSandingPrevention[boolean]`: Possibility of preventing the use of sanding.
- `hasShuntingRestrictions[boolean]`: Indicates the presence of shunting restrictions.
- `hasSignalProcessingDerailmentFunction[boolean]`: Presence of derailment prevention and detection by signal processing.
- `hasTrainIntegrityConfirmation[boolean]`: Managing information about the completeness of the train
- `hasWheelSlideProtectionSystem[boolean]`: Indicates the presence of a wheel slide protection system.
- `includedVersionsVariant[string]`: Reserved for VehicleTypes authorised under the Fourth Railway Package (Since 2018/545). Complementing the vehicleTypeNumber of 10 characters, is a combination of maximally two 3-digit groups ('ZZZ[-VVV]'), which represent the type's evolution after creation, as versions (of variants), variants (of variants), be it never as variants of versions.
- `isPassByNoiseMeasuredUnderReferenceConditions[boolean]`: Pass-by noise level was measured under reference conditions.
- `isTransportableOnFerry[boolean]`: Indicates the suitability for transport on ferries.
- `legacyRadioSystem[uri]`: Indication of radio legacy systems installed. (RINF/ERATV register parameter index: 1.1.1.3.6.1, 1.2.1.1.5.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Legacy Radio Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/legacy-radio-systems/LegacyRadioSystems), 133 concepts, enumerated below from era-skos.
- `legacyRadioSystemComment[string]`: ADDITIONAL COMMENTS ON: Class B or other radio systems installed
- `lengthOfVehicle[number]`: 
- `loadingPlatformHeight[integer]`: Height of loading platform (for flat wagons and combined transport), given in mm.
- `manufacturingCountry[uri]`: Indicates the country in which a vehicle or vehicle type is manufactured. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `massPerWheel[number]`: Mass per wheel, given in kg.
- `maxDistConsecutiveAxle[integer]`: Indication of maximum permitted distance between two consecutive axles in case of TSI non-compliance, given in millimetres.
- `maxFlangeHeight[number]`: Deprecated according to the amendment to the Regulation (EU) 2019/777. However, the parameter remains as it is also an ERATV parameter. Maximum flange height, given in millimetres.
- `maxLengthVehicleNose[integer]`: Maximum length of the vehicle nose.
- `maximumAverageDeceleration[number]`: Maximum train deceleration given in m/s².
- `maximumBrakeThermalEnergyCapacity[number]`: Maximum brake thermal energy capacity given in kJ
- `maximumContactWireHeight[number]`: Indication of the maximum contact wire height expressed in metres. (RINF/ERATV register parameter index: 1.1.1.2.2.5)
- `maximumDesignSpeed[number]`: Maximum design speed.
- `maximumLocomotivesCoupled[integer]`: Maximum number of trainsets or locomotives coupled together in multiple operation.
- `minAxleLoad[number]`: Minimum (permitted) axle load, given in tonnes.
- `minDistConsecutiveAxle[integer]`: 
- `minDistFirstLastAxle[integer]`: 
- `minFlangeHeight[number]`: 
- `minFlangeThickness[number]`: 
- `minInServiceWheelDiameter[integer]`: Minimum in-service wheel diameter expressed in millimetres.
- `minRimWidth[number]`: Minimum wheel rim width
- `minWheelDiameter[integer]`: 
- `minimumConcaveVerticalRadius[number]`: Minimum vertical concave curve radius capability.
- `minimumConvexVerticalRadius[number]`: Minimum vertical convex curve radius capability.
- `minimumHorizontalRadius[number]`: Radius of the smallest horizontal curve of the track in metres. (RINF/ERATV register parameter index: 1.1.1.1.3.7, 1.2.2.0.3.2)
- `nonCodedRestrictions[string]`: Groups the non-coded restrictions, as a set of sentences. Can be used for any subClassOf `era:Restriction`.
- `numberOfToilet[integer]`: Number of toilets.
- `operationalMassNormalPayload[integer]`: Operational mass under normal payload.
- `operationalMassWorkingOrder[integer]`: Operational mass in working order.
- `parkingBrakeMaximumGradient[number]`: Maximum gradient on which the unit is kept immobilised by the parking brake alone (if the vehicle is fitted with it).
- `passByNoiseLevel[number]`: Pass-by noise level given in dB(A).
- `permissiblePayloadForLineCategory[object]`: Permissible payload for different line categories. Embeds era:PermissiblePayload (source 'stub' value class, not separately identified).
  - `forLineCategory[uri]`: Allows to link a configuration parameter set to a line category Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
  - `permissiblePayloadMass[number]`: 
- `portableBoardingAids[string]`: Description of any portable boarding aids if considered in the design of the vehicle for meeting the PRM TSI requirements.
- `previousVehicleType[uri]`: Denotes a previous VehicleType.
- `prioritySeat[string]`: Number of priority seats (min to max number).
- `prmAccessibleToilet[integer]`: Number of PRM accessible toilets.
- `protectionLegacySystem[uri]`: Indication of which class B system is installed. (RINF/ERATV register parameter index: 1.1.1.3.5.3, 1.2.1.1.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Train Protection Legacy Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/train-protection-legacy-systems/TrainProtectionLegacySystems), 136 concepts, enumerated below from era-skos.
- `protectionLegacySystemComment[string]`: ADDITIONAL COMMENTS ON: Class B or other train protection, control and warning systems installed
- `radioSwitchOverSpecialCondition[string]`: Special conditions implemented on-board to switch over between different radio systems. Given as combination of systems installed on board ('System XX'_'System YY').
- `railInclination[uri]`: An angle defining the inclination of the head of a rail relative to the running surface. (RINF/ERATV register parameter index: 1.1.1.1.4.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Rail Inclinations' SKOS concept scheme (http://data.europa.eu/949/concepts/rail-inclinations/RailInclinations), 22 concepts, enumerated below from era-skos.
- `safeConsistLengthInformationNecessary[uri]`: Indication whether safe consist train length information from on-board is required to access the line for safety reasons and the required safety integrity level. (RINF/ERATV register parameter index: 1.1.1.3.2.11, 1.2.1.1.1.11) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Safe Consistent Length required with SIL' SKOS concept scheme (http://data.europa.eu/949/concepts/safe-consist-length/SafeConsistLengthNecessary), 3 concepts, enumerated below from era-skos.
- `sleepingPlace[string]`: Number of sleeping places (min to max number)
- `snowIceHailConditions[uri]`: Snow, ice and hail conditions. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Ice Conditions' SKOS concept scheme (http://data.europa.eu/949/concepts/ice-conditions/IceConditions), 5 concepts, enumerated below from era-skos.
- `startingNoiseLevel[number]`: starting noise level given in dB(A).
- `staticAxleLoadExceptionalPayload[number]`: Static axle load under exceptional payload.
- `staticAxleLoadNormalPayload[number]`: Static axle load under normal payload.
- `staticAxleLoadWorkingOrder[number]`: Static axle load in working order.
- `stationaryNoiseLevel[number]`: stationary noise level given in dB(A).
- `supportedPlatformHeight[uri]`: Platform height for which the vehicle is designed. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Platform Heights' SKOS concept scheme (http://data.europa.eu/949/concepts/platform-heights/PlatformHeights), 67 concepts, enumerated below from era-skos.
- `temperatureRange[uri]`: Temperature range for unrestricted access to the line. (RINF/ERATV register parameter index: 1.1.1.1.2.6) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Temperature ranges' SKOS concept scheme (http://data.europa.eu/949/concepts/temperature-ranges/TemperatureRanges), 4 concepts, enumerated below from era-skos.
- `thermalCapacityDistance[number]`: Thermal capacity distance. If no reference case is indicated.
- `thermalCapacityGradient[number]`: Thermal capacity gradient (If no reference case is indicated)
- `thermalCapacitySpeed[number]`: Thermal capacity speed (If no reference case is indicated)
- `thermalCapacityTSIReference[uri]`: Reference case of a TSI thermal capacity. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Thermal Capacity TSI References' SKOS concept scheme (http://data.europa.eu/949/concepts/thermal-capacity/ThermalCapacityTSIReferences), 4 concepts, enumerated below from era-skos.
- `thermalCapacityTime[number]`: Thermal capacity time (If no reference case is indicated)
- `totalVehicleMass[integer]`: Total vehicle mass (for each vehicle of the unit), given in kg.
- `trainControlSwitchOverSpecialCondition[string]`: Special conditions implemented on-board to switch over between different train protection control and warning systems. Given as combination of systems installed on board ('System XX'_'System YY').
- `trainDetectionSystemType[uri]`: Indication of types of train detection systems installed. (RINF/ERATV register parameter index: 1.1.1.3.7.1.1, 1.2.1.1.3.1.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Train Detection Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/train-detection/TrainDetectionSystems), 4 concepts, enumerated below from era-skos.
- `typeVersionId[uri]`: Indicates the registrationVersion with Ids 10, 20 and 30 indicating registration according to Directive 2008/57/EC and implementing Decision 2011/665/EU, and 40 and 50 indicating registration according to regime described in Directive 2008/57/EC. The allowed values for this property belong to the SKOS Concept Scheme http://data.europa.eu/949/concepts/type-version-ids/TypeVersionIds. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Vehicle Type Version Ids' SKOS concept scheme (http://data.europa.eu/949/concepts/type-version-ids/TypeVersionIds), 5 concepts, enumerated below from era-skos.
- `typeVersionNumber[string]`: Serial number that identifies a vehicle type.
- `usesGroup555[boolean]`: Indication if group 555 is used trackside or whether onboard has Voice SIM Card support for Group ID 555. (RINF/ERATV register parameter index: 1.1.1.3.3.4, 1.2.1.1.2.4)
- `vehicleCategory[uri]`: Indicates the core purpose of a railway vehicle: delivering traction, transporting goods or passengers or serving as a special vehicle. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Vehicle Categories' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/Categories), 4 concepts, enumerated below from era-skos.
- `vehicleContactForce[number]`: Mean contact force.
- `vehicleContactForceFormula[string]`: Contact force formula.
- `vehicleMaxSandingOutput[number]`: Vehicle Maximum sanding output, given in grams per second.
- `vehicleSubCategory[uri]`: Indicates the further classification (but not any family/platform) of vehicles within a vehicle category. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Vehicle Categories' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/Categories), 4 concepts, enumerated below from era-skos.
- `vehicleTypeCategory[uri]`: Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Vehicle Categories' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/Categories), 4 concepts, enumerated below from era-skos.
- `vehicleTypeManufacturer[uri]`: VehicleType Manufacturer identification and contact data Target type (OrganisationRole) is published under the era-rinf standard.
- `vehicleTypeNumber[string]`: Each type of vehicle shall receive a number consisting of 10 digits with the structure as in Annex III of the ERATV Decision. For the full Vehicle Identifier, use `dcterms:identifier`. For the complement before Fourth Railway package, use `era:includedVersions`. For the complements after the Fourth Railway Package, use `era:includedVersionsVariant`.
- `vehicleTypePlatform[string]`: The Type Holder's name for the Type's Family/Platform, as encoded in the first set of 3 numbers in the `dcterms:identifier` of the Type.
- `vehicleTypeSubCategory[uri]`: Indicates the further classification (but not any family/platform) of vehicles within a vehicle category. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Vehicle Sub Categories' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/SubCategories), 26 concepts, enumerated below from era-skos.
- `vehiclesComposingFixedFormation[integer]`: Number of vehicles composing the fixed formation (for fixed formation only). Note: the value is mandatory for all vehicle categories. If the vehicle is composed of only one car, the indicated value shall be '1'.
- `voiceGSMRNetwork[uri]`: Voice SIM Card GSM-R Home Network Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'GSM-R Networks' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-networks/GSMRNetworks), 40 concepts, enumerated below from era-skos.
- `voiceOperationalCommImpl[string]`: Voice and operational communication implementation.
- `voiceRadioCompatible[uri]`: Radio requirements used for demonstrating technical compatibility voice. (RINF/ERATV register parameter index: 1.1.1.3.3.9, 1.2.1.1.2.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Radio System Compatibilities Voice' SKOS concept scheme (http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/RadioSystemCompatibilitiesVoice), 17 concepts, enumerated below from era-skos.
- `wagonDerailmentFunction[uri]`: Presence and type of derailment detection and prevention function(s). Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Wagon Derailment Protection/Warning Functions' SKOS concept scheme (http://data.europa.eu/949/concepts/wagon-derailment-function/WagonDerailmentFunction), 4 concepts, enumerated below from era-skos.
- `wheelSetGauge[uri]`: A single value expressed in millimetres that identifies the track gauge. (RINF/ERATV register parameter index: 1.1.1.1.4.1, 1.2.1.0.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Nominal Track Gauges' SKOS concept scheme (http://data.europa.eu/949/concepts/nominal-track-gauges/NominalTrackGauges), 8 concepts, enumerated below from era-skos.
- `wheelSetGaugeChangeoverFacility[uri]`: Wheelset gauge changeover facility. The allowed values for this property belong to the SKOS Concept Scheme http://data.europa.eu/949/concepts/gauge-changeover-facilities/GaugeChangeoverFacilities Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Gauge Changeover Facilities' SKOS concept scheme (http://data.europa.eu/949/concepts/gauge-changeover-facilities/GaugeChangeoverFacilities), 10 concepts, enumerated below from era-skos.
- `wheelSetGaugeTransformationMethod[string]`: Wheel gauge transformation method. Defined if more than one wheel gauges have been selected.
- `wheelchairSleepingPlace[string]`: Number of wheelchair accessible sleeping places (min to max number).
- `wheelchairSpace[string]`: Number of wheelchair spaces (min to max number).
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
VehicleType:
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
      - VehicleType
      description: NGSI-LD Entity type. It must be equal to 'VehicleType'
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
    alternativeTypeName:
      type: string
      description: |-
        Alternative name of a vehicle type.
        For the type name, use `rdfs:label`.
      x-ngsi:
        type: Property
    altitudeRange:
      type: string
      description: Altitude range A1, A2 or A<integer> (integer era:altitudeRangeDetail).
      x-ngsi:
        type: Property
    altitudeRangeDetail:
      type: integer
      description: Altitude range value for 'X' if value 'AX' is selected in altitude range.
      x-ngsi:
        type: Property
    assessedCantDeficiency:
      type: integer
      description: Cant deficiency (maximum uncompensated lateral acceleration) for which the vehicle has been assessed. For dual gauge vehicles values for each gauge have to be indicated.
      x-ngsi:
        type: Property
    atoCommunicationSystem:
      type: string
      format: uri
      description: 'Supported ATO communication systems from trackside. (RINF/ERATV register parameter index: 1.1.1.3.13.3, 1.2.1.1.10.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ATO Communication System'' SKOS concept scheme (http://data.europa.eu/949/concepts/ato-commsys/ATOCommSystem), 2 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/ato-commsys/gsmr
      - http://data.europa.eu/949/concepts/ato-commsys/public
    atoOnBoardImplementation:
      type: string
      description: ATO on-board implementation.
      x-ngsi:
        type: Property
    atoSystemVersion:
      type: string
      format: uri
      description: 'ATO system version according to the specification referenced in TSI CCS 2023/1695 (RINF/ERATV register parameter index: 1.1.1.3.13.2, 1.2.1.1.10.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ATO System Versions'' SKOS concept scheme (http://data.europa.eu/949/concepts/ato-s-versions/ATOSystemVersions), 2 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/ato-s-versions/0
      - http://data.europa.eu/949/concepts/ato-s-versions/1
    axleBearingConditionMonitoring:
      type: string
      format: uri
      description: 'Axle bearing condition monitoring. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Axle Bearing Condition Monitoring'' SKOS concept scheme (http://data.europa.eu/949/concepts/axle-monitoring/AxleBearingMonitoring), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/axle-monitoring/eratv/Not_applicable_due_to_low_travelling_speed_acc_to_iDeBo_Assessment
      - http://data.europa.eu/949/concepts/axle-monitoring/eratv/Onboard
      - http://data.europa.eu/949/concepts/axle-monitoring/eratv/SpecificCase
      - http://data.europa.eu/949/concepts/axle-monitoring/eratv/Trackside
    axleSpacing:
      type: string
      description: 'Position of the axles along the unit. a: Distance between axles; b: Distance from end axle to the end of the nearest coupling plane; c: distance between two inside axles.'
      x-ngsi:
        type: Property
    axleSpacingDistance:
      type: object
      description: 'Position of the axles along the unit. a: Distance between axles; b: Distance from end axle to the end of the nearest coupling plane; c: distance between two inside axles. Embeds era:AxleSpacing (source ''stub'' value class, not separately identified).'
      x-ngsi:
        type: Property
      properties:
        axleSpacingDistanceA:
          type: number
          description: 'Position of the axles along the unit: a: Distance between axles'
          x-ngsi:
            type: Property
        axleSpacingDistanceB:
          type: number
          description: 'Position of the axles along the unit: b: Distance from end axle to the end of the nearest coupling plane'
          x-ngsi:
            type: Property
        axleSpacingDistanceC:
          type: number
          description: 'Position of the axles along the unit: c: distance between two inside axles.'
          x-ngsi:
            type: Property
        axleSpacingExplanation:
          type: string
          description: Explanation of the values for a, b and c
          x-ngsi:
            type: Property
    boardingAids:
      type: string
      description: Description of any integrated boarding aids (if provided).
      x-ngsi:
        type: Property
    brakeWeightPercentage:
      type: string
      description: Brake weight percentage (lambda) or Braked mass.
      x-ngsi:
        type: Property
    certificate:
      type: string
      format: uri
      description: |-
        For this Vehicle Type (and its underlying authorisation cases),
        - the type or design examination certificate (`era:CertificationLevelDocument`) described in the relevant verification module as issued by Notified Bodies, supporting the EC Declaration(s) of Verification for the subsystems in scope of the type's authorisation by an authorizing entity.
        - a National certificate reference (`vpa:EvidenceDocument`)

        Use only if no link can be made with the underlying authorisation and its presented certificates. Target type (EvidenceDocument) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    compatibleWithLineCategory:
      type: string
      format: uri
      description: 'Indicates the EN line categories with which a vehicle type is compatible. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Line Categories'' SKOS concept scheme (http://data.europa.eu/949/concepts/line-category/LineCategories), 14 concepts, enumerated below from era-skos.'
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
    configDependentParameter:
      type: string
      format: uri
      description: This property is used to link a vehicle type with a configuration parameter set, which is a group of parameters which depend on a VehicleTypeConfiguration.
      x-ngsi:
        type: Relationship
    dangerousGoodsTankCode:
      type: string
      description: Dangerous goods for which the vehicle is suitable (tank code).
      x-ngsi:
        type: Property
    dataGSMRNetwork:
      type: string
      format: uri
      description: 'Data SIM Card GSM-R Home Network. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''GSM-R Networks'' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-networks/GSMRNetworks), 40 concepts, enumerated below from era-skos.'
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
    dataRadioCompatible:
      type: string
      format: uri
      description: 'Radio requirements used for demonstrating technical compatibility data. (RINF/ERATV register parameter index: 1.1.1.3.3.10, 1.2.1.1.2.10) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Radio System Compatibilities Data'' SKOS concept scheme (http://data.europa.eu/949/concepts/radio-system-compatibilities-data/RadioSystemCompatibilitiesData), 37 concepts, enumerated below from era-skos.'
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
    designMassExceptionalPayload:
      type: integer
      description: Design mass under exceptional payload.
      x-ngsi:
        type: Property
    designMassNormalPayload:
      type: integer
      description: Design mass under normal payload.
      x-ngsi:
        type: Property
    designMassWorkingOrder:
      type: integer
      description: Design mass in working order.
      x-ngsi:
        type: Property
    drivingCabs:
      type: integer
      description: |-
        Number of driving cabs.

        For vehicle types without driving cabs, this property should not be used, or the number of driving cabs is to be set to zero (0).
      x-ngsi:
        type: Property
    endCouplingType:
      type: string
      format: uri
      description: 'Type of end coupling (indicating tensile and compressive forces). Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''End Coupling Type'' SKOS concept scheme (http://data.europa.eu/949/concepts/end-coupling-type/EndCouplingType), 76 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/1-mn-according-to-en-15566-a1-article-4-1
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/1000_kN_850_kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/100kN_draw_hook_850_kN_coupler
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/1350_1500_kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/1350kN_screw_coupling_and_1500kN_draw_hook
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/1_side_manual_-_UIC_1_side_GF
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/850_Kn_screw_coupling
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Alternative_manual_end_coupling
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic_Type_10
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic_Type_10_Dellner_Nordic_variant
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic_Type_10_Scharfenberg
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic_Type_10_Schwab
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic_Type_10_tensile_force1000_kN_compressive_force_1500_kN_yield
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic_Type_12
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic_Type_12_Scharfenberg
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic_Type_35_Scharfenberg
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic_coupler_DELLNER_Typ_12
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Automatic_coupler_with_integrated_screw_coupler
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/C
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/C_according_to_UIC_520_app._8
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Coupleur_inter-caisse_manuel_UIC_520
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Crochet_1500_kN_tendeur_dattelage_1350_kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Dellner_Type_12_Autocoupler
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Draw_gear_and_hook_1000kN_Screw_coupler_850kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Drawhook
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Ext_1_Coupleur_automatique_FKG-15-10-59R-EL
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/FK-15-8-5-200H_EL_Schwab
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/GF_Coupling_on_drivers_cab_side_manual_UIC_on_other_side
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Inter_machine_coupling_acc_to_EN_15746-1_with_towing_rod
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Manual
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Manual_Tensile_force_850_kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Manual_UIC_135_100_t
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Manual_UIC_135_150t
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Manual_UIC_85_100_t
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Manual_UIC_type_1_buffer_1500_k_Fdraw_gear
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Manual_coupling_SA3
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Manual_semi-permament
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/No_standard
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/None
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Other_specify
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/RG_15_1000kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/RK900
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Ringfeder_86_G_145_Ringfeder_4040_G145
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Rockinger_RO841B4
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/SA-3_Couplers
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/SA-3_Couplers_Automatic_coupler_with_integrated_screw_coupler
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/SA-3_coupler_with_integrated_screw_coupler
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Scharfenberg
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Scharfenberg_Typ_20
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Scharfenberg_type_GF_traction_1000_N_compression_1500_N
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Schwab
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Schwab_FK-15-8-5-200_H-EL
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Screw_coupling_850_kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Semi-Automatic
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Tensile_1000_kN_compressive_1500_kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Type_10_Nordic
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/UIC
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/UIC_520
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/UIC_850_kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/UIC_hook_crew_coupling_122t_ultimate_force
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/UIC_skruvkoppel
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/Vapiti
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/buffer_1500_kN_draw_gear_1000_kN_screw_coupling_850_kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/buffer_1500_kN_draw_gear_1000_kN_screw_coupling_KL_850_kN_screw_coupling_KL2_1350_kN
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/crochet_de_traction
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/crochet_de_traction_pas_de_tendeur
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/draw_gear_Stabeg_KN_5019_buffer
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/manual_1-000kN_tensile_300kN_Buffer_coupler_compressive_force
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/manual_and_automatic
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/mechanically_and_pneumatically_COUPLING
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/pouze_pro_nouzove_odtazeni
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/screw_coupling
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/semi-permanent_coupler
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/type_330
      - http://data.europa.eu/949/concepts/end-coupling-type/eratv/with_screw
    energySupplySystem:
      type: string
      format: uri
      description: 'Indication of the traction supply system (nominal voltage and frequency). (RINF/ERATV register parameter index: 1.1.1.2.2.1.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Energy Supply Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/energy-supply-systems/EnergySupplySystems), 19 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/energy-supply-systems/AC10
      - http://data.europa.eu/949/concepts/energy-supply-systems/AC20
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC30
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC40
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC60
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC70
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC80
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC90
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1-2kv
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1000V-ac-16-2-3hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1000v-ac-50hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1500v-ac-50hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/3x400v-50hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/autonomous
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/dc-1-5kv-specific-case-fr
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/hybrid
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/none-for-hauled-passenger-vehicles-and-special-vehicles
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/notFitted
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/three-phase
    etcsBaseline:
      type: string
      format: uri
      description: 'ETCS baseline installed lineside. (RINF/ERATV register parameter index: 1.1.1.3.2.2, 1.2.1.1.1.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS Baselines'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-baselines/ETCSBaselines), 7 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-baselines/00
      - http://data.europa.eu/949/concepts/etcs-baselines/10
      - http://data.europa.eu/949/concepts/etcs-baselines/20
      - http://data.europa.eu/949/concepts/etcs-baselines/30
      - http://data.europa.eu/949/concepts/etcs-baselines/40
      - http://data.europa.eu/949/concepts/etcs-baselines/50
      - http://data.europa.eu/949/concepts/etcs-baselines/60
    etcsBaselineCompatibility:
      type: string
      format: uri
      description: 'If the ETCS Baseline.Version is not fully compatible, it shall be indicated (use era:etcsBaselineIncompleteCompatibility for textual). Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    etcsDataCommApp:
      type: string
      description: Data communication application for ETCS implementation.
      x-ngsi:
        type: Property
    etcsEquipmentOnBoardLevel:
      type: string
      format: uri
      description: 'ETCS equipment on-board and its level. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS Equipment Levels'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/ETCSEquipmentLevels), 17 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_860_EC_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2008_386_EC_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2012_463_EU_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2012_696_EU_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2012_696_EU_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2015_14_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2015_14_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2019_776_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2019_776_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2020_420_Only_German_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2020_420_Only_German_Set_3
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation__EU_2020_387_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Regulation_2016_919_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Regulation_2016_919_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Regulation_2016_919_Set_3
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/eratv/Regulation_2020_387_Set_3
    etcsInfill:
      type: string
      format: uri
      description: 'Information about installed trackside equipment capable to transmit infill information by loop or Global System for Mobile communications for Railways (GSM-R) for level 1 installations. (RINF/ERATV register parameter index: 1.1.1.3.2.4, 1.2.1.1.1.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS Infills'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-infills/ETCSInfills), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-infills/10
      - http://data.europa.eu/949/concepts/etcs-infills/20
      - http://data.europa.eu/949/concepts/etcs-infills/30
      - http://data.europa.eu/949/concepts/etcs-infills/40
    etcsNationalApplications:
      type: string
      description: ETCS national applications implemented (NID_XUSER of Packet 44).
      x-ngsi:
        type: Property
    etcsOnBoardImplementation:
      type: string
      description: ETCS on-board implementation.
      x-ngsi:
        type: Property
    etcsOnboardSystemVersions:
      type: string
      format: uri
      description: 'Envelope of legally operated ETCS system versions Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS M Versions'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-m-versions/ETCSMVersions), 8 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-m-versions/00
      - http://data.europa.eu/949/concepts/etcs-m-versions/10
      - http://data.europa.eu/949/concepts/etcs-m-versions/11
      - http://data.europa.eu/949/concepts/etcs-m-versions/20
      - http://data.europa.eu/949/concepts/etcs-m-versions/21
      - http://data.europa.eu/949/concepts/etcs-m-versions/22
      - http://data.europa.eu/949/concepts/etcs-m-versions/23
      - http://data.europa.eu/949/concepts/etcs-m-versions/30
    etcsSystemCompatibility:
      type: string
      format: uri
      description: 'ETCS requirements used for demonstrating technical compatibility. (RINF/ERATV register parameter index: 1.1.1.3.2.9, 1.2.1.1.1.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS System Compatibilities'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-system-compatibilities/ETCSSystemCompatibilities), 146 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/10
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/101
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/102
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/103
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/105
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/106
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/107
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/108
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/109
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/110
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/111
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/112
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/113
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/114
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/115
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/116
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/117
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/118
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/119
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/120
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/121
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/122
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/123
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/124
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/125
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/126
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/127
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/128
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/20
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/201
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/202
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/203
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/204
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/205
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/206
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/207
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/208
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/209
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/210
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/211
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/212
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/213
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/214
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/215
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/216
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/217
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/218
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/219
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/220
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/221
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/222
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/223
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/224
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/225
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/226
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/227
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/228
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/229
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/230
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/231
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/237
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/239
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/240
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/241
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/242
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/243
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/245
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/246
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/247
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/248
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/249
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/250
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/251
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/252
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/253
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/254
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/255
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/256
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/257
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/258
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/259
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/260
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/261
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/263
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/266
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/267
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/268
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/269
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/270
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/271
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/272
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/273
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/280
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/281
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/282
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/283
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/284
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/285
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/286
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/287
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/288
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/289
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/290
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/291
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/292
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/293
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/294
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/295
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/296
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/297
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/298
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/299
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/30
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/300
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/301
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/50
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/60
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/70
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/71
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/72
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/73
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/74
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/75
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/76
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/77
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/78
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/79
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/80
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/81
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/82
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/83
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/84
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/85
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/86
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/87
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/88
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/89
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/90
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/91
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/92
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/93
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/94
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/95
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/96
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/eratv/ESC-NP-CCS7-4a
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/eratv/Not-applicable
    fireSafetyCategory:
      type: string
      format: uri
      description: 'Fire safety category for tunnels. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Rolling Stock Fire Categories'' SKOS concept scheme (http://data.europa.eu/949/concepts/rolling-stock-fire/Categories), 9 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/rolling-stock-fire/10
      - http://data.europa.eu/949/concepts/rolling-stock-fire/20
      - http://data.europa.eu/949/concepts/rolling-stock-fire/30
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/10
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/20
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/no-category-acceptable-in-unnels-shorter-then-1km
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/not-applicable
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/otm
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/srt-tsi
    fixedSeats:
      type: string
      description: Number of fixed seats (min to max number).
      x-ngsi:
        type: Property
    gaugingProfile:
      type: string
      format: uri
      description: 'Gauges as defined in European standard or other local gauges, including lower or upper part. (RINF/ERATV register parameter index: 1.1.1.1.3.1.1, 1.2.1.0.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Gauging Profiles'' SKOS concept scheme (http://data.europa.eu/949/concepts/gaugings/GaugingProfiles), 101 concepts, enumerated below from era-skos.'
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
    gsmRRadioDataCommunication:
      type: string
      format: uri
      description: 'GSM-R Radio Data communication on board and its Baseline. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''GSM-R Radio Data Communications'' SKOS concept scheme (http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/GSMRRadioDataCommunications), 14 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Decision_2006_860_EC_Set_1
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Decision_2012_463_EU_Set_1
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Decision_2012_696_EU_Set_1
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Decision_2012_696_EU_Set_2
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Decision_2012_88_EU_Set_1
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Decision_2015_14_Set_1
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Implementing_Regulation_EU_2019_776_Set_1
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Implementing_Regulation_EU_2019_776_Set_2
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Implementing_Regulation_EU_2020420_Only_German_Set_2
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Implementing_Regulation_EU_2020_420_Only_German_Set_1
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Implementing_Regulation_EU_2020_420_Only_German_Set_3
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/None
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Regulation_2016_919_Set_1
      - http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Regulation_2016_919_Set_2
    gsmRSetsInDrivingCab:
      type: integer
      description: Number of GSM-R mobile sets in driving cab for data transmission.
      x-ngsi:
        type: Property
    gsmRVersion:
      type: string
      format: uri
      description: 'GSM-R functional requirements specification (FRS) and system requirements specification (SRS) in accordance with the specification respectively referenced in Appendix A-1, index [E] and index [F], version number or baseline installed. (RINF/ERATV register parameter index: 1.1.1.3.3.1, 1.2.1.1.2.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''GSM-R Versions'' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-versions/GSMRVersions), 13 concepts, enumerated below from era-skos.'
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
    hasBrakingPerformance:
      type: object
      description: Braking performance of a vehicle type (configuration). Embeds era:BrakingPerformance (source 'stub' value class, not separately identified).
      x-ngsi:
        type: Property
      properties:
        serviceBrakingProfile:
          type: string
          format: uri
          description: 'Service Brake: Stopping distance and deceleration profile for specific load condition at design maximum speed.'
          x-ngsi:
            type: Relationship
        withBrakedMass:
          type: number
          description: Braked mass.
          x-ngsi:
            type: Property
        withBrakedMassPercentage:
          type: number
          description: Braked mass percentage (lambda).
          x-ngsi:
            type: Property
    hasCantDefficiencyCompensation:
      type: boolean
      description: Vehicle equipped with a cant deficiency compensation system (tilting vehicle).
      x-ngsi:
        type: Property
    hasCantDeficiencyCompensation:
      type: boolean
      description: Vehicle equipped with a cant deficiency compensation system (tilting vehicle).
      x-ngsi:
        type: Property
    hasCurrentLimitation:
      type: boolean
      description: Electric units equipped with power or current limitation function.
      x-ngsi:
        type: Property
    hasEddyCurrentBrake:
      type: boolean
      description: Eddy current track brake fitted. New property defined to distinguish it from eddyCurrentBraking which is a RINF SKOS property.
      x-ngsi:
        type: Property
    hasEddyCurrentBrakePrevention:
      type: boolean
      description: Possibility of preventing the use of the eddy current track brake (only if fitted with eddy current brake)
      x-ngsi:
        type: Property
    hasFerromagneticWheelMaterial:
      type: boolean
      description: Wheel material is ferromagnetic.
      x-ngsi:
        type: Property
    hasFlangeLubrication:
      type: boolean
      description: Indicates if the vehicle type is fitted for flange lubrication.
      x-ngsi:
        type: Property
    hasLubricationDevicePrevention:
      type: boolean
      description: Possibility of preventing the use of the lubrication device (only if fitted with flange lubrication).
      x-ngsi:
        type: Property
    hasMagneticBrake:
      type: boolean
      description: Magnetic track brake fitted. New property defined to distinguish it from magneticBraking which is a RINF SKOS property.
      x-ngsi:
        type: Property
    hasMagneticBrakePrevention:
      type: boolean
      description: Possibility of preventing the use of the magnetic track brake (only if fitted with magnetic brake)
      x-ngsi:
        type: Property
    hasMandatoryParkingBrake:
      type: boolean
      description: All vehicles of this type must be equipped with a parking brake (parking brake mandatory for vehicles of this type).
      x-ngsi:
        type: Property
    hasOnboardDerailmentFunction:
      type: boolean
      description: Presence of derailment prevention and detection function.
      x-ngsi:
        type: Property
    hasParkingBrake:
      type: boolean
      description: Indicates if a vehicle type (configuration) has a parking brake.
      x-ngsi:
        type: Property
    hasRegenerativeBrake:
      type: boolean
      description: Indication whether regenerative braking is permitted or not.
      x-ngsi:
        type: Property
    hasRegenerativeBrakePrevention:
      type: boolean
      description: Possibility of preventing the use of the regenerative brake (only if fitted with regenerative brake).
      x-ngsi:
        type: Property
    hasSandingPrevention:
      type: boolean
      description: Possibility of preventing the use of sanding.
      x-ngsi:
        type: Property
    hasShuntingRestrictions:
      type: boolean
      description: Indicates the presence of shunting restrictions.
      x-ngsi:
        type: Property
    hasSignalProcessingDerailmentFunction:
      type: boolean
      description: Presence of derailment prevention and detection by signal processing.
      x-ngsi:
        type: Property
    hasTrainIntegrityConfirmation:
      type: boolean
      description: Managing information about the completeness of the train
      x-ngsi:
        type: Property
    hasWheelSlideProtectionSystem:
      type: boolean
      description: Indicates the presence of a wheel slide protection system.
      x-ngsi:
        type: Property
    includedVersionsVariant:
      type: string
      description: |-
        Reserved for VehicleTypes authorised under the Fourth Railway Package (Since 2018/545).

        Complementing the vehicleTypeNumber of 10 characters, is a combination of maximally two 3-digit groups ('ZZZ[-VVV]'), which represent
        the type's evolution after creation, as versions (of variants), variants (of variants), be it never as variants of versions.
      x-ngsi:
        type: Property
    isPassByNoiseMeasuredUnderReferenceConditions:
      type: boolean
      description: Pass-by noise level was measured under reference conditions.
      x-ngsi:
        type: Property
    isTransportableOnFerry:
      type: boolean
      description: Indicates the suitability for transport on ferries.
      x-ngsi:
        type: Property
    legacyRadioSystem:
      type: string
      format: uri
      description: 'Indication of radio legacy systems installed. (RINF/ERATV register parameter index: 1.1.1.3.6.1, 1.2.1.1.5.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Legacy Radio Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/legacy-radio-systems/LegacyRadioSystems), 133 concepts, enumerated below from era-skos.'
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
    legacyRadioSystemComment:
      type: string
      description: 'ADDITIONAL COMMENTS ON: Class B or other radio systems installed'
      x-ngsi:
        type: Property
    lengthOfVehicle:
      type: number
      description: ''
      x-ngsi:
        type: Property
    loadingPlatformHeight:
      type: integer
      description: Height of loading platform (for flat wagons and combined transport), given in mm.
      x-ngsi:
        type: Property
    manufacturingCountry:
      type: string
      format: uri
      description: 'Indicates the country in which a vehicle or vehicle type is manufactured. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    massPerWheel:
      type: number
      description: Mass per wheel, given in kg.
      x-ngsi:
        type: Property
    maxDistConsecutiveAxle:
      type: integer
      description: Indication of maximum permitted distance between two consecutive axles in case of TSI non-compliance, given in millimetres.
      x-ngsi:
        type: Property
    maxFlangeHeight:
      type: number
      description: Deprecated according to the amendment to the Regulation (EU) 2019/777. However, the parameter remains as it is also an ERATV parameter. Maximum flange height, given in millimetres.
      x-ngsi:
        type: Property
    maxLengthVehicleNose:
      type: integer
      description: Maximum length of the vehicle nose.
      x-ngsi:
        type: Property
    maximumAverageDeceleration:
      type: number
      description: Maximum train deceleration given in m/s².
      x-ngsi:
        type: Property
    maximumBrakeThermalEnergyCapacity:
      type: number
      description: Maximum brake thermal energy capacity given in kJ
      x-ngsi:
        type: Property
    maximumContactWireHeight:
      type: number
      description: 'Indication of the maximum contact wire height expressed in metres. (RINF/ERATV register parameter index: 1.1.1.2.2.5)'
      x-ngsi:
        type: Property
    maximumDesignSpeed:
      type: number
      description: Maximum design speed.
      x-ngsi:
        type: Property
    maximumLocomotivesCoupled:
      type: integer
      description: Maximum number of trainsets or locomotives coupled together in multiple operation.
      x-ngsi:
        type: Property
    minAxleLoad:
      type: number
      description: Minimum (permitted) axle load, given in tonnes.
      x-ngsi:
        type: Property
    minDistConsecutiveAxle:
      type: integer
      description: ''
      x-ngsi:
        type: Property
    minDistFirstLastAxle:
      type: integer
      description: ''
      x-ngsi:
        type: Property
    minFlangeHeight:
      type: number
      description: ''
      x-ngsi:
        type: Property
    minFlangeThickness:
      type: number
      description: ''
      x-ngsi:
        type: Property
    minInServiceWheelDiameter:
      type: integer
      description: Minimum in-service wheel diameter expressed in millimetres.
      x-ngsi:
        type: Property
    minRimWidth:
      type: number
      description: Minimum wheel rim width
      x-ngsi:
        type: Property
    minWheelDiameter:
      type: integer
      description: ''
      x-ngsi:
        type: Property
    minimumConcaveVerticalRadius:
      type: number
      description: Minimum vertical concave curve radius capability.
      x-ngsi:
        type: Property
    minimumConvexVerticalRadius:
      type: number
      description: Minimum vertical convex curve radius capability.
      x-ngsi:
        type: Property
    minimumHorizontalRadius:
      type: number
      description: 'Radius of the smallest horizontal curve of the track in metres. (RINF/ERATV register parameter index: 1.1.1.1.3.7, 1.2.2.0.3.2)'
      x-ngsi:
        type: Property
    nonCodedRestrictions:
      type: string
      description: Groups the non-coded restrictions, as a set of sentences. Can be used for any subClassOf `era:Restriction`.
      x-ngsi:
        type: Property
    numberOfToilet:
      type: integer
      description: Number of toilets.
      x-ngsi:
        type: Property
    operationalMassNormalPayload:
      type: integer
      description: Operational mass under normal payload.
      x-ngsi:
        type: Property
    operationalMassWorkingOrder:
      type: integer
      description: Operational mass in working order.
      x-ngsi:
        type: Property
    parkingBrakeMaximumGradient:
      type: number
      description: Maximum gradient on which the unit is kept immobilised by the parking brake alone (if the vehicle is fitted with it).
      x-ngsi:
        type: Property
    passByNoiseLevel:
      type: number
      description: Pass-by noise level given in dB(A).
      x-ngsi:
        type: Property
    permissiblePayloadForLineCategory:
      type: object
      description: Permissible payload for different line categories. Embeds era:PermissiblePayload (source 'stub' value class, not separately identified).
      x-ngsi:
        type: Property
      properties:
        forLineCategory:
          type: string
          format: uri
          description: 'Allows to link a configuration parameter set to a line category Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
          x-ngsi:
            type: Property
        permissiblePayloadMass:
          type: number
          description: ''
          x-ngsi:
            type: Property
    portableBoardingAids:
      type: string
      description: Description of any portable boarding aids if considered in the design of the vehicle for meeting the PRM TSI requirements.
      x-ngsi:
        type: Property
    previousVehicleType:
      type: string
      format: uri
      description: Denotes a previous VehicleType.
      x-ngsi:
        type: Relationship
    prioritySeat:
      type: string
      description: Number of priority seats (min to max number).
      x-ngsi:
        type: Property
    prmAccessibleToilet:
      type: integer
      description: Number of PRM accessible toilets.
      x-ngsi:
        type: Property
    protectionLegacySystem:
      type: string
      format: uri
      description: 'Indication of which class B system is installed. (RINF/ERATV register parameter index: 1.1.1.3.5.3, 1.2.1.1.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Train Protection Legacy Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/train-protection-legacy-systems/TrainProtectionLegacySystems), 136 concepts, enumerated below from era-skos.'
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
    protectionLegacySystemComment:
      type: string
      description: 'ADDITIONAL COMMENTS ON: Class B or other train protection, control and warning systems installed'
      x-ngsi:
        type: Property
    radioSwitchOverSpecialCondition:
      type: string
      description: Special conditions implemented on-board to switch over between different radio systems. Given as combination of systems installed on board ('System XX'_'System YY').
      x-ngsi:
        type: Property
    railInclination:
      type: string
      format: uri
      description: 'An angle defining the inclination of the head of a rail relative to the running surface. (RINF/ERATV register parameter index: 1.1.1.1.4.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Rail Inclinations'' SKOS concept scheme (http://data.europa.eu/949/concepts/rail-inclinations/RailInclinations), 22 concepts, enumerated below from era-skos.'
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
    safeConsistLengthInformationNecessary:
      type: string
      format: uri
      description: 'Indication whether safe consist train length information from on-board is required to access the line for safety reasons and the required safety integrity level. (RINF/ERATV register parameter index: 1.1.1.3.2.11, 1.2.1.1.1.11) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Safe Consistent Length required with SIL'' SKOS concept scheme (http://data.europa.eu/949/concepts/safe-consist-length/SafeConsistLengthNecessary), 3 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/safe-consist-length/00
      - http://data.europa.eu/949/concepts/safe-consist-length/02
      - http://data.europa.eu/949/concepts/safe-consist-length/04
    sleepingPlace:
      type: string
      description: Number of sleeping places (min to max number)
      x-ngsi:
        type: Property
    snowIceHailConditions:
      type: string
      format: uri
      description: 'Snow, ice and hail conditions. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Ice Conditions'' SKOS concept scheme (http://data.europa.eu/949/concepts/ice-conditions/IceConditions), 5 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/ice-conditions/Nominal
      - http://data.europa.eu/949/concepts/ice-conditions/S1
      - http://data.europa.eu/949/concepts/ice-conditions/S2
      - http://data.europa.eu/949/concepts/ice-conditions/S3
      - http://data.europa.eu/949/concepts/ice-conditions/Severe
    startingNoiseLevel:
      type: number
      description: starting noise level given in dB(A).
      x-ngsi:
        type: Property
    staticAxleLoadExceptionalPayload:
      type: number
      description: Static axle load under exceptional payload.
      x-ngsi:
        type: Property
    staticAxleLoadNormalPayload:
      type: number
      description: Static axle load under normal payload.
      x-ngsi:
        type: Property
    staticAxleLoadWorkingOrder:
      type: number
      description: Static axle load in working order.
      x-ngsi:
        type: Property
    stationaryNoiseLevel:
      type: number
      description: stationary noise level given in dB(A).
      x-ngsi:
        type: Property
    supportedPlatformHeight:
      type: string
      format: uri
      description: 'Platform height for which the vehicle is designed. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Platform Heights'' SKOS concept scheme (http://data.europa.eu/949/concepts/platform-heights/PlatformHeights), 67 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/platform-heights/10
      - http://data.europa.eu/949/concepts/platform-heights/100
      - http://data.europa.eu/949/concepts/platform-heights/110
      - http://data.europa.eu/949/concepts/platform-heights/120
      - http://data.europa.eu/949/concepts/platform-heights/130
      - http://data.europa.eu/949/concepts/platform-heights/140
      - http://data.europa.eu/949/concepts/platform-heights/150
      - http://data.europa.eu/949/concepts/platform-heights/160
      - http://data.europa.eu/949/concepts/platform-heights/20
      - http://data.europa.eu/949/concepts/platform-heights/220
      - http://data.europa.eu/949/concepts/platform-heights/30
      - http://data.europa.eu/949/concepts/platform-heights/300
      - http://data.europa.eu/949/concepts/platform-heights/350
      - http://data.europa.eu/949/concepts/platform-heights/380
      - http://data.europa.eu/949/concepts/platform-heights/40
      - http://data.europa.eu/949/concepts/platform-heights/50
      - http://data.europa.eu/949/concepts/platform-heights/60
      - http://data.europa.eu/949/concepts/platform-heights/70
      - http://data.europa.eu/949/concepts/platform-heights/80
      - http://data.europa.eu/949/concepts/platform-heights/90
      - http://data.europa.eu/949/concepts/platform-heights/eratv/0
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1-47m
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1030
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1070_1150
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1080
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1190_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1_060
      - http://data.europa.eu/949/concepts/platform-heights/eratv/200-550
      - http://data.europa.eu/949/concepts/platform-heights/eratv/250-350
      - http://data.europa.eu/949/concepts/platform-heights/eratv/250-550_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/250_300
      - http://data.europa.eu/949/concepts/platform-heights/eratv/265
      - http://data.europa.eu/949/concepts/platform-heights/eratv/270
      - http://data.europa.eu/949/concepts/platform-heights/eratv/290
      - http://data.europa.eu/949/concepts/platform-heights/eratv/300-1000
      - http://data.europa.eu/949/concepts/platform-heights/eratv/300-900mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/300_to_1000_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/320
      - http://data.europa.eu/949/concepts/platform-heights/eratv/350_550
      - http://data.europa.eu/949/concepts/platform-heights/eratv/350_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/350_mm_to_760_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/360
      - http://data.europa.eu/949/concepts/platform-heights/eratv/380_550
      - http://data.europa.eu/949/concepts/platform-heights/eratv/385
      - http://data.europa.eu/949/concepts/platform-heights/eratv/385-750
      - http://data.europa.eu/949/concepts/platform-heights/eratv/385-760
      - http://data.europa.eu/949/concepts/platform-heights/eratv/500
      - http://data.europa.eu/949/concepts/platform-heights/eratv/530
      - http://data.europa.eu/949/concepts/platform-heights/eratv/540_760
      - http://data.europa.eu/949/concepts/platform-heights/eratv/550_1150
      - http://data.europa.eu/949/concepts/platform-heights/eratv/550_760
      - http://data.europa.eu/949/concepts/platform-heights/eratv/585
      - http://data.europa.eu/949/concepts/platform-heights/eratv/600
      - http://data.europa.eu/949/concepts/platform-heights/eratv/650
      - http://data.europa.eu/949/concepts/platform-heights/eratv/700
      - http://data.europa.eu/949/concepts/platform-heights/eratv/70_550
      - http://data.europa.eu/949/concepts/platform-heights/eratv/750
      - http://data.europa.eu/949/concepts/platform-heights/eratv/760_840
      - http://data.europa.eu/949/concepts/platform-heights/eratv/790
      - http://data.europa.eu/949/concepts/platform-heights/eratv/800
      - http://data.europa.eu/949/concepts/platform-heights/eratv/830
      - http://data.europa.eu/949/concepts/platform-heights/eratv/860
      - http://data.europa.eu/949/concepts/platform-heights/eratv/915_1100
      - http://data.europa.eu/949/concepts/platform-heights/eratv/915_to_1100mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/Over_than_900mm_until_1150mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/from_300_to_1000_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/from_300_to_900_mm
    temperatureRange:
      type: string
      format: uri
      description: 'Temperature range for unrestricted access to the line. (RINF/ERATV register parameter index: 1.1.1.1.2.6) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Temperature ranges'' SKOS concept scheme (http://data.europa.eu/949/concepts/temperature-ranges/TemperatureRanges), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/temperature-ranges/10
      - http://data.europa.eu/949/concepts/temperature-ranges/20
      - http://data.europa.eu/949/concepts/temperature-ranges/30
      - http://data.europa.eu/949/concepts/temperature-ranges/40
    thermalCapacityDistance:
      type: number
      description: Thermal capacity distance. If no reference case is indicated.
      x-ngsi:
        type: Property
    thermalCapacityGradient:
      type: number
      description: Thermal capacity gradient (If no reference case is indicated)
      x-ngsi:
        type: Property
    thermalCapacitySpeed:
      type: number
      description: Thermal capacity speed (If no reference case is indicated)
      x-ngsi:
        type: Property
    thermalCapacityTSIReference:
      type: string
      format: uri
      description: 'Reference case of a TSI thermal capacity. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Thermal Capacity TSI References'' SKOS concept scheme (http://data.europa.eu/949/concepts/thermal-capacity/ThermalCapacityTSIReferences), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/thermal-capacity/eratv/Reference_case_60_km_h_21_mm_m_45_min
      - http://data.europa.eu/949/concepts/thermal-capacity/eratv/Reference_case_70_km_h_21_mm_m_40_km
      - http://data.europa.eu/949/concepts/thermal-capacity/eratv/Reference_case_90_of_design_speed_Category_1_of_HS_INF_TSI_Dec_2008_217_EC
      - http://data.europa.eu/949/concepts/thermal-capacity/eratv/Reference_case_of_80_km_h_21_mm_m_46_km
    thermalCapacityTime:
      type: number
      description: Thermal capacity time (If no reference case is indicated)
      x-ngsi:
        type: Property
    totalVehicleMass:
      type: integer
      description: Total vehicle mass (for each vehicle of the unit), given in kg.
      x-ngsi:
        type: Property
    trainControlSwitchOverSpecialCondition:
      type: string
      description: Special conditions implemented on-board to switch over between different train protection control and warning systems. Given as combination of systems installed on board ('System XX'_'System YY').
      x-ngsi:
        type: Property
    trainDetectionSystemType:
      type: string
      format: uri
      description: 'Indication of types of train detection systems installed. (RINF/ERATV register parameter index: 1.1.1.3.7.1.1, 1.2.1.1.3.1.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Train Detection Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/train-detection/TrainDetectionSystems), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/train-detection/10
      - http://data.europa.eu/949/concepts/train-detection/20
      - http://data.europa.eu/949/concepts/train-detection/30
      - http://data.europa.eu/949/concepts/train-detection/eratv/axle-counters
    typeVersionId:
      type: string
      format: uri
      description: |-
        Indicates the registrationVersion with Ids 10, 20 and 30 indicating registration according to Directive 2008/57/EC and implementing Decision 2011/665/EU, and 40 and 50 indicating registration according to regime described in Directive 2008/57/EC.
        The allowed values for this property belong to the SKOS Concept Scheme http://data.europa.eu/949/concepts/type-version-ids/TypeVersionIds. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Vehicle Type Version Ids' SKOS concept scheme (http://data.europa.eu/949/concepts/type-version-ids/TypeVersionIds), 5 concepts, enumerated below from era-skos.
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/type-version-ids/eratv/10
      - http://data.europa.eu/949/concepts/type-version-ids/eratv/20
      - http://data.europa.eu/949/concepts/type-version-ids/eratv/30
      - http://data.europa.eu/949/concepts/type-version-ids/eratv/40
      - http://data.europa.eu/949/concepts/type-version-ids/eratv/50
    typeVersionNumber:
      type: string
      description: Serial number that identifies a vehicle type.
      x-ngsi:
        type: Property
    usesGroup555:
      type: boolean
      description: 'Indication if group 555 is used trackside or whether onboard has Voice SIM Card support for Group ID 555. (RINF/ERATV register parameter index: 1.1.1.3.3.4, 1.2.1.1.2.4)'
      x-ngsi:
        type: Property
    vehicleCategory:
      type: string
      format: uri
      description: 'Indicates the core purpose of a railway vehicle: delivering traction, transporting goods or passengers or serving as a special vehicle. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Vehicle Categories'' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/Categories), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/vehicle-types/1X
      - http://data.europa.eu/949/concepts/vehicle-types/3X-4X
      - http://data.europa.eu/949/concepts/vehicle-types/5X
      - http://data.europa.eu/949/concepts/vehicle-types/7X
    vehicleContactForce:
      type: number
      description: Mean contact force.
      x-ngsi:
        type: Property
    vehicleContactForceFormula:
      type: string
      description: Contact force formula.
      x-ngsi:
        type: Property
    vehicleMaxSandingOutput:
      type: number
      description: Vehicle Maximum sanding output, given in grams per second.
      x-ngsi:
        type: Property
    vehicleSubCategory:
      type: string
      format: uri
      description: 'Indicates the further classification (but not any family/platform) of vehicles within a vehicle category. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Vehicle Categories'' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/Categories), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/vehicle-types/1X
      - http://data.europa.eu/949/concepts/vehicle-types/3X-4X
      - http://data.europa.eu/949/concepts/vehicle-types/5X
      - http://data.europa.eu/949/concepts/vehicle-types/7X
    vehicleTypeCategory:
      type: string
      format: uri
      description: 'Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Vehicle Categories'' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/Categories), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/vehicle-types/1X
      - http://data.europa.eu/949/concepts/vehicle-types/3X-4X
      - http://data.europa.eu/949/concepts/vehicle-types/5X
      - http://data.europa.eu/949/concepts/vehicle-types/7X
    vehicleTypeManufacturer:
      type: string
      format: uri
      description: VehicleType Manufacturer identification and contact data Target type (OrganisationRole) is published under the era-rinf standard.
      x-ngsi:
        type: Relationship
    vehicleTypeNumber:
      type: string
      description: |-
        Each type of vehicle shall receive a number consisting of 10 digits with the structure as in Annex III of the ERATV Decision.

        For the full Vehicle Identifier, use `dcterms:identifier`.
        For the complement before Fourth Railway package, use `era:includedVersions`.
        For the complements after the Fourth Railway Package, use `era:includedVersionsVariant`.
      x-ngsi:
        type: Property
    vehicleTypePlatform:
      type: string
      description: The Type Holder's name for the Type's Family/Platform, as encoded in the first set of 3 numbers in the `dcterms:identifier` of the Type.
      x-ngsi:
        type: Property
    vehicleTypeSubCategory:
      type: string
      format: uri
      description: 'Indicates the further classification (but not any family/platform) of vehicles within a vehicle category. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Vehicle Sub Categories'' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/SubCategories), 26 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/vehicle-types/CarCarrier
      - http://data.europa.eu/949/concepts/vehicle-types/Coach
      - http://data.europa.eu/949/concepts/vehicle-types/DrivingCoach
      - http://data.europa.eu/949/concepts/vehicle-types/DrivingVan
      - http://data.europa.eu/949/concepts/vehicle-types/EmergencyVehicles
      - http://data.europa.eu/949/concepts/vehicle-types/EnvrionmentVehicles
      - http://data.europa.eu/949/concepts/vehicle-types/FixedRakeOfCoaches
      - http://data.europa.eu/949/concepts/vehicle-types/FreightTrainset
      - http://data.europa.eu/949/concepts/vehicle-types/FreightWagon
      - http://data.europa.eu/949/concepts/vehicle-types/FreightWagonsRake
      - http://data.europa.eu/949/concepts/vehicle-types/HauledSpecialVehicle
      - http://data.europa.eu/949/concepts/vehicle-types/InfraInspectionVehicles
      - http://data.europa.eu/949/concepts/vehicle-types/Locomotive
      - http://data.europa.eu/949/concepts/vehicle-types/OnTrackMachines
      - http://data.europa.eu/949/concepts/vehicle-types/OtherHauledPassenger
      - http://data.europa.eu/949/concepts/vehicle-types/OtherTractionVehicles
      - http://data.europa.eu/949/concepts/vehicle-types/PassengerTrainset
      - http://data.europa.eu/949/concepts/vehicle-types/PersonnelCarriage
      - http://data.europa.eu/949/concepts/vehicle-types/PowerUnit
      - http://data.europa.eu/949/concepts/vehicle-types/Railcar
      - http://data.europa.eu/949/concepts/vehicle-types/RoadRailVehicles
      - http://data.europa.eu/949/concepts/vehicle-types/SelfPropelledSpecialVehicle
      - http://data.europa.eu/949/concepts/vehicle-types/SeparateRailBogies
      - http://data.europa.eu/949/concepts/vehicle-types/Shunter
      - http://data.europa.eu/949/concepts/vehicle-types/TramTrain
      - http://data.europa.eu/949/concepts/vehicle-types/Van
    vehiclesComposingFixedFormation:
      type: integer
      description: 'Number of vehicles composing the fixed formation (for fixed formation only). Note: the value is mandatory for all vehicle categories. If the vehicle is composed of only one car, the indicated value shall be ''1''.'
      x-ngsi:
        type: Property
    voiceGSMRNetwork:
      type: string
      format: uri
      description: 'Voice SIM Card GSM-R Home Network Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''GSM-R Networks'' SKOS concept scheme (http://data.europa.eu/949/concepts/gsmr-networks/GSMRNetworks), 40 concepts, enumerated below from era-skos.'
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
    voiceOperationalCommImpl:
      type: string
      description: Voice and operational communication implementation.
      x-ngsi:
        type: Property
    voiceRadioCompatible:
      type: string
      format: uri
      description: 'Radio requirements used for demonstrating technical compatibility voice. (RINF/ERATV register parameter index: 1.1.1.3.3.9, 1.2.1.1.2.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Radio System Compatibilities Voice'' SKOS concept scheme (http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/RadioSystemCompatibilitiesVoice), 17 concepts, enumerated below from era-skos.'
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
    wagonDerailmentFunction:
      type: string
      format: uri
      description: 'Presence and type of derailment detection and prevention function(s). Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Wagon Derailment Protection/Warning Functions'' SKOS concept scheme (http://data.europa.eu/949/concepts/wagon-derailment-function/WagonDerailmentFunction), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/wagon-derailment-function/eratv/00
      - http://data.europa.eu/949/concepts/wagon-derailment-function/eratv/01
      - http://data.europa.eu/949/concepts/wagon-derailment-function/eratv/10
      - http://data.europa.eu/949/concepts/wagon-derailment-function/eratv/11
    wheelSetGauge:
      type: string
      format: uri
      description: 'A single value expressed in millimetres that identifies the track gauge. (RINF/ERATV register parameter index: 1.1.1.1.4.1, 1.2.1.0.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Nominal Track Gauges'' SKOS concept scheme (http://data.europa.eu/949/concepts/nominal-track-gauges/NominalTrackGauges), 8 concepts, enumerated below from era-skos.'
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
    wheelSetGaugeChangeoverFacility:
      type: string
      format: uri
      description: 'Wheelset gauge changeover facility. The allowed values for this property belong to the SKOS Concept Scheme http://data.europa.eu/949/concepts/gauge-changeover-facilities/GaugeChangeoverFacilities Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Gauge Changeover Facilities'' SKOS concept scheme (http://data.europa.eu/949/concepts/gauge-changeover-facilities/GaugeChangeoverFacilities), 10 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/1-435mm_1-668mm
      - http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/1435_1668mm_bogie_axle_change
      - http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/Bogie_axle_change
      - http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/Exchange_of_the_wheelset
      - http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/Manual_change_of_wheelsets
      - http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/NA
      - http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/SEMIAUTOMATICO
      - http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/TSI_WAG_7_1_2_c_The_unit_must_not_be_equipped_with_variable_gauge_wheelsets
      - http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/change_of_wheelsets_at_the_border_line
      - http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/exchange_of_bogie_1-435mm_1-668mm_incl_CFCB
    wheelSetGaugeTransformationMethod:
      type: string
      description: Wheel gauge transformation method. Defined if more than one wheel gauges have been selected.
      x-ngsi:
        type: Property
    wheelchairSleepingPlace:
      type: string
      description: Number of wheelchair accessible sleeping places (min to max number).
      x-ngsi:
        type: Property
    wheelchairSpace:
      type: string
      description: Number of wheelchair spaces (min to max number).
      x-ngsi:
        type: Property
  type: object
  description: |-
    Vehicle Type (era:VehicleType's own definition, verbatim, in the source ontology): A vehicle type that has been authorized to operate on the EU railway infrastructure. Type means a vehicle type defining the basic design characteristics of the vehicle as covered by a type or design examination certificate described in the relevant verification module.

    Basic design characteristics means the parameters that are used to identify the vehicle type as specified in the issued vehicle type authorisation and recorded in the European Register of Authorised Vehicle Types ('ERATV').

    The above mentioned certificate should be documented using era:certificate.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,ERATV,Railway,VehicleType
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleType/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### VehicleType NGSI-v2 key-values Example

Here is an example of a VehicleType in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleType:vt-fictorail-x40",
  "type": "VehicleType",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "alternativeTypeName": "Fictorail X40",
  "altitudeRange": "A1",
  "altitudeRangeDetail": 1000,
  "assessedCantDeficiency": 153,
  "atoCommunicationSystem": "http://data.europa.eu/949/concepts/ato-commsys/gsmr",
  "atoOnBoardImplementation": "Ato On Board Implementation",
  "atoSystemVersion": "http://data.europa.eu/949/concepts/ato-s-versions/0",
  "axleBearingConditionMonitoring": "http://data.europa.eu/949/concepts/axle-monitoring/eratv/Not_applicable_due_to_low_travelling_speed_acc_to_iDeBo_Assessment",
  "axleSpacing": "a=2500mm, b=2200mm, c=17500mm",
  "axleSpacingDistance": {
    "axleSpacingDistanceA": 2500.0,
    "axleSpacingDistanceB": 2200.0,
    "axleSpacingDistanceC": 17500.0,
    "axleSpacingExplanation": "Standard bogie spacing"
  },
  "boardingAids": "Integrated retractable step",
  "brakeWeightPercentage": "135",
  "certificate": "urn:ngsi-ld:EvidenceDocument:ed1",
  "compatibleWithLineCategory": "http://data.europa.eu/949/concepts/line-category/10",
  "configDependentParameter": "urn:ngsi-ld:VehicleTypeConfigParameterSet:vtcps1",
  "dangerousGoodsTankCode": "not applicable",
  "dataGSMRNetwork": "http://data.europa.eu/949/concepts/gsmr-networks/10",
  "dataRadioCompatible": "http://data.europa.eu/949/concepts/radio-system-compatibilities-data/10",
  "designMassExceptionalPayload": 52000,
  "designMassNormalPayload": 48000,
  "designMassWorkingOrder": 42000,
  "drivingCabs": 2,
  "endCouplingType": "http://data.europa.eu/949/concepts/end-coupling-type/eratv/1-mn-according-to-en-15566-a1-article-4-1",
  "energySupplySystem": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10",
  "etcsBaseline": "http://data.europa.eu/949/concepts/etcs-baselines/00",
  "etcsBaselineCompatibility": "http://data.europa.eu/949/concepts/etcs-baseline-compatibility/Baseline3Release2",
  "etcsDataCommApp": "GSM-R packet radio",
  "etcsEquipmentOnBoardLevel": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1",
  "etcsInfill": "http://data.europa.eu/949/concepts/etcs-infills/10",
  "etcsNationalApplications": "None",
  "etcsOnBoardImplementation": "ETCS Baseline 3 Release 2 on-board unit",
  "etcsOnboardSystemVersions": "http://data.europa.eu/949/concepts/etcs-m-versions/00",
  "etcsSystemCompatibility": "http://data.europa.eu/949/concepts/etcs-system-compatibilities/10",
  "fireSafetyCategory": "http://data.europa.eu/949/concepts/rolling-stock-fire/10",
  "fixedSeats": "80 to 84",
  "gaugingProfile": "http://data.europa.eu/949/concepts/gaugings/10",
  "gsmRRadioDataCommunication": "http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Decision_2006_860_EC_Set_1",
  "gsmRSetsInDrivingCab": 2,
  "gsmRVersion": "http://data.europa.eu/949/concepts/gsmr-versions/00",
  "hasBrakingPerformance": {
    "serviceBrakingProfile": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
    "withBrakedMass": 56700.0,
    "withBrakedMassPercentage": 135.0
  },
  "hasCantDefficiencyCompensation": true,
  "hasCantDeficiencyCompensation": true,
  "hasCurrentLimitation": true,
  "hasEddyCurrentBrake": true,
  "hasEddyCurrentBrakePrevention": true,
  "hasFerromagneticWheelMaterial": true,
  "hasFlangeLubrication": true,
  "hasLubricationDevicePrevention": true,
  "hasMagneticBrake": true,
  "hasMagneticBrakePrevention": true,
  "hasMandatoryParkingBrake": true,
  "hasOnboardDerailmentFunction": true,
  "hasParkingBrake": true,
  "hasRegenerativeBrake": true,
  "hasRegenerativeBrakePrevention": true,
  "hasSandingPrevention": true,
  "hasShuntingRestrictions": true,
  "hasSignalProcessingDerailmentFunction": true,
  "hasTrainIntegrityConfirmation": true,
  "hasWheelSlideProtectionSystem": true,
  "includedVersionsVariant": "10",
  "isPassByNoiseMeasuredUnderReferenceConditions": true,
  "isTransportableOnFerry": true,
  "legacyRadioSystem": "http://data.europa.eu/949/concepts/legacy-radio-systems/01",
  "legacyRadioSystemComment": "No Class B radio installed",
  "lengthOfVehicle": 25.0,
  "loadingPlatformHeight": 1200,
  "manufacturingCountry": "http://data.europa.eu/949/concepts/manufacturing-country/FR",
  "massPerWheel": 850.0,
  "maxDistConsecutiveAxle": 17500,
  "maxFlangeHeight": 36.0,
  "maxLengthVehicleNose": 4200,
  "maximumAverageDeceleration": 1.15,
  "maximumBrakeThermalEnergyCapacity": 3600.0,
  "maximumContactWireHeight": 760.0,
  "maximumDesignSpeed": 160.0,
  "maximumLocomotivesCoupled": 2,
  "minAxleLoad": 5.0,
  "minDistConsecutiveAxle": 1600,
  "minDistFirstLastAxle": 14200,
  "minFlangeHeight": 27.0,
  "minFlangeThickness": 22.0,
  "minInServiceWheelDiameter": 760,
  "minRimWidth": 133.0,
  "minWheelDiameter": 330,
  "minimumConcaveVerticalRadius": 500.0,
  "minimumConvexVerticalRadius": 1600.0,
  "minimumHorizontalRadius": 150.0,
  "nonCodedRestrictions": "None beyond those listed in the authorisation decision.",
  "numberOfToilet": 2,
  "operationalMassNormalPayload": 48500,
  "operationalMassWorkingOrder": 42500,
  "parkingBrakeMaximumGradient": 35.0,
  "passByNoiseLevel": 82.0,
  "permissiblePayloadForLineCategory": {
    "forLineCategory": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
    "permissiblePayloadMass": 6000.0
  },
  "portableBoardingAids": "Manual ramp available on request",
  "previousVehicleType": "urn:ngsi-ld:VehicleType:vt-fictorail-x40",
  "prioritySeat": "4",
  "prmAccessibleToilet": 1,
  "protectionLegacySystem": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00",
  "protectionLegacySystemComment": "No Class B train protection installed",
  "radioSwitchOverSpecialCondition": "Manual switch-over at national border, driver-initiated",
  "railInclination": "http://data.europa.eu/949/concepts/rail-inclinations/0",
  "safeConsistLengthInformationNecessary": "http://data.europa.eu/949/concepts/safe-consist-length/00",
  "sleepingPlace": "0",
  "snowIceHailConditions": "http://data.europa.eu/949/concepts/ice-conditions/Nominal",
  "startingNoiseLevel": 82.0,
  "staticAxleLoadExceptionalPayload": 22.5,
  "staticAxleLoadNormalPayload": 22.5,
  "staticAxleLoadWorkingOrder": 10.0,
  "stationaryNoiseLevel": 65.0,
  "supportedPlatformHeight": "http://data.europa.eu/949/concepts/platform-heights/40",
  "temperatureRange": "http://data.europa.eu/949/concepts/temperature-ranges/10",
  "thermalCapacityDistance": 26.0,
  "thermalCapacityGradient": 21.0,
  "thermalCapacitySpeed": 160.0,
  "thermalCapacityTSIReference": "http://data.europa.eu/949/concepts/thermal-capacity/eratv/Reference_case_60_km_h_21_mm_m_45_min",
  "thermalCapacityTime": 900.0,
  "totalVehicleMass": 84000,
  "trainControlSwitchOverSpecialCondition": "Automatic STM transition below 10 km/h",
  "trainDetectionSystemType": "http://data.europa.eu/949/concepts/train-detection/10",
  "typeVersionId": "http://data.europa.eu/949/concepts/type-version-ids/eratv/10",
  "typeVersionNumber": "1",
  "usesGroup555": true,
  "vehicleCategory": "http://data.europa.eu/949/concepts/vehicle-types/1X",
  "vehicleContactForce": 90.0,
  "vehicleContactForceFormula": "0.00097v + 70 (N), v in km/h",
  "vehicleMaxSandingOutput": 5.0,
  "vehicleSubCategory": "http://data.europa.eu/949/concepts/vehicle-types/1X",
  "vehicleTypeCategory": "http://data.europa.eu/949/concepts/vehicle-types/1X",
  "vehicleTypeManufacturer": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "vehicleTypeNumber": "0040000123456",
  "vehicleTypePlatform": "X40-PLATFORM",
  "vehicleTypeSubCategory": "http://data.europa.eu/949/concepts/vehicle-types/CarCarrier",
  "vehiclesComposingFixedFormation": 4,
  "voiceGSMRNetwork": "http://data.europa.eu/949/concepts/gsmr-networks/10",
  "voiceOperationalCommImpl": "GSM-R voice, cab radio",
  "voiceRadioCompatible": "http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/10",
  "wagonDerailmentFunction": "http://data.europa.eu/949/concepts/wagon-derailment-function/eratv/00",
  "wheelSetGauge": "http://data.europa.eu/949/concepts/nominal-track-gauges/30",
  "wheelSetGaugeChangeoverFacility": "http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/1-435mm_1-668mm",
  "wheelSetGaugeTransformationMethod": "not applicable",
  "wheelchairSleepingPlace": "0",
  "wheelchairSpace": "2"
}
```

</details>

#### VehicleType NGSI-v2 normalized Example

Here is an example of a VehicleType in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleType:vt-fictorail-x40",
  "type": "VehicleType",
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
  "alternativeTypeName": {
    "type": "Text",
    "value": "Fictorail X40"
  },
  "altitudeRange": {
    "type": "Text",
    "value": "A1"
  },
  "altitudeRangeDetail": {
    "type": "Number",
    "value": 1000
  },
  "assessedCantDeficiency": {
    "type": "Number",
    "value": 153
  },
  "atoCommunicationSystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/ato-commsys/gsmr"
  },
  "atoOnBoardImplementation": {
    "type": "Text",
    "value": "Ato On Board Implementation"
  },
  "atoSystemVersion": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/ato-s-versions/0"
  },
  "axleBearingConditionMonitoring": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/axle-monitoring/eratv/Not_applicable_due_to_low_travelling_speed_acc_to_iDeBo_Assessment"
  },
  "axleSpacing": {
    "type": "Text",
    "value": "a=2500mm, b=2200mm, c=17500mm"
  },
  "axleSpacingDistance": {
    "type": "StructuredValue",
    "value": {
      "axleSpacingDistanceA": 2500.0,
      "axleSpacingDistanceB": 2200.0,
      "axleSpacingDistanceC": 17500.0,
      "axleSpacingExplanation": "Standard bogie spacing"
    }
  },
  "boardingAids": {
    "type": "Text",
    "value": "Integrated retractable step"
  },
  "brakeWeightPercentage": {
    "type": "Text",
    "value": "135"
  },
  "certificate": {
    "type": "URL",
    "value": "urn:ngsi-ld:EvidenceDocument:ed1"
  },
  "compatibleWithLineCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/line-category/10"
  },
  "configDependentParameter": {
    "type": "URL",
    "value": "urn:ngsi-ld:VehicleTypeConfigParameterSet:vtcps1"
  },
  "dangerousGoodsTankCode": {
    "type": "Text",
    "value": "not applicable"
  },
  "dataGSMRNetwork": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gsmr-networks/10"
  },
  "dataRadioCompatible": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/radio-system-compatibilities-data/10"
  },
  "designMassExceptionalPayload": {
    "type": "Number",
    "value": 52000
  },
  "designMassNormalPayload": {
    "type": "Number",
    "value": 48000
  },
  "designMassWorkingOrder": {
    "type": "Number",
    "value": 42000
  },
  "drivingCabs": {
    "type": "Number",
    "value": 2
  },
  "endCouplingType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/end-coupling-type/eratv/1-mn-according-to-en-15566-a1-article-4-1"
  },
  "energySupplySystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10"
  },
  "etcsBaseline": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-baselines/00"
  },
  "etcsBaselineCompatibility": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-baseline-compatibility/Baseline3Release2"
  },
  "etcsDataCommApp": {
    "type": "Text",
    "value": "GSM-R packet radio"
  },
  "etcsEquipmentOnBoardLevel": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1"
  },
  "etcsInfill": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-infills/10"
  },
  "etcsNationalApplications": {
    "type": "Text",
    "value": "None"
  },
  "etcsOnBoardImplementation": {
    "type": "Text",
    "value": "ETCS Baseline 3 Release 2 on-board unit"
  },
  "etcsOnboardSystemVersions": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-m-versions/00"
  },
  "etcsSystemCompatibility": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-system-compatibilities/10"
  },
  "fireSafetyCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/rolling-stock-fire/10"
  },
  "fixedSeats": {
    "type": "Text",
    "value": "80 to 84"
  },
  "gaugingProfile": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gaugings/10"
  },
  "gsmRRadioDataCommunication": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Decision_2006_860_EC_Set_1"
  },
  "gsmRSetsInDrivingCab": {
    "type": "Number",
    "value": 2
  },
  "gsmRVersion": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gsmr-versions/00"
  },
  "hasBrakingPerformance": {
    "type": "StructuredValue",
    "value": {
      "serviceBrakingProfile": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
      "withBrakedMass": 56700.0,
      "withBrakedMassPercentage": 135.0
    }
  },
  "hasCantDefficiencyCompensation": {
    "type": "Boolean",
    "value": true
  },
  "hasCantDeficiencyCompensation": {
    "type": "Boolean",
    "value": true
  },
  "hasCurrentLimitation": {
    "type": "Boolean",
    "value": true
  },
  "hasEddyCurrentBrake": {
    "type": "Boolean",
    "value": true
  },
  "hasEddyCurrentBrakePrevention": {
    "type": "Boolean",
    "value": true
  },
  "hasFerromagneticWheelMaterial": {
    "type": "Boolean",
    "value": true
  },
  "hasFlangeLubrication": {
    "type": "Boolean",
    "value": true
  },
  "hasLubricationDevicePrevention": {
    "type": "Boolean",
    "value": true
  },
  "hasMagneticBrake": {
    "type": "Boolean",
    "value": true
  },
  "hasMagneticBrakePrevention": {
    "type": "Boolean",
    "value": true
  },
  "hasMandatoryParkingBrake": {
    "type": "Boolean",
    "value": true
  },
  "hasOnboardDerailmentFunction": {
    "type": "Boolean",
    "value": true
  },
  "hasParkingBrake": {
    "type": "Boolean",
    "value": true
  },
  "hasRegenerativeBrake": {
    "type": "Boolean",
    "value": true
  },
  "hasRegenerativeBrakePrevention": {
    "type": "Boolean",
    "value": true
  },
  "hasSandingPrevention": {
    "type": "Boolean",
    "value": true
  },
  "hasShuntingRestrictions": {
    "type": "Boolean",
    "value": true
  },
  "hasSignalProcessingDerailmentFunction": {
    "type": "Boolean",
    "value": true
  },
  "hasTrainIntegrityConfirmation": {
    "type": "Boolean",
    "value": true
  },
  "hasWheelSlideProtectionSystem": {
    "type": "Boolean",
    "value": true
  },
  "includedVersionsVariant": {
    "type": "Text",
    "value": "10"
  },
  "isPassByNoiseMeasuredUnderReferenceConditions": {
    "type": "Boolean",
    "value": true
  },
  "isTransportableOnFerry": {
    "type": "Boolean",
    "value": true
  },
  "legacyRadioSystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/legacy-radio-systems/01"
  },
  "legacyRadioSystemComment": {
    "type": "Text",
    "value": "No Class B radio installed"
  },
  "lengthOfVehicle": {
    "type": "Number",
    "value": 25.0
  },
  "loadingPlatformHeight": {
    "type": "Number",
    "value": 1200
  },
  "manufacturingCountry": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/manufacturing-country/FR"
  },
  "massPerWheel": {
    "type": "Number",
    "value": 850.0
  },
  "maxDistConsecutiveAxle": {
    "type": "Number",
    "value": 17500
  },
  "maxFlangeHeight": {
    "type": "Number",
    "value": 36.0
  },
  "maxLengthVehicleNose": {
    "type": "Number",
    "value": 4200
  },
  "maximumAverageDeceleration": {
    "type": "Number",
    "value": 1.15
  },
  "maximumBrakeThermalEnergyCapacity": {
    "type": "Number",
    "value": 3600.0
  },
  "maximumContactWireHeight": {
    "type": "Number",
    "value": 760.0
  },
  "maximumDesignSpeed": {
    "type": "Number",
    "value": 160.0
  },
  "maximumLocomotivesCoupled": {
    "type": "Number",
    "value": 2
  },
  "minAxleLoad": {
    "type": "Number",
    "value": 5.0
  },
  "minDistConsecutiveAxle": {
    "type": "Number",
    "value": 1600
  },
  "minDistFirstLastAxle": {
    "type": "Number",
    "value": 14200
  },
  "minFlangeHeight": {
    "type": "Number",
    "value": 27.0
  },
  "minFlangeThickness": {
    "type": "Number",
    "value": 22.0
  },
  "minInServiceWheelDiameter": {
    "type": "Number",
    "value": 760
  },
  "minRimWidth": {
    "type": "Number",
    "value": 133.0
  },
  "minWheelDiameter": {
    "type": "Number",
    "value": 330
  },
  "minimumConcaveVerticalRadius": {
    "type": "Number",
    "value": 500.0
  },
  "minimumConvexVerticalRadius": {
    "type": "Number",
    "value": 1600.0
  },
  "minimumHorizontalRadius": {
    "type": "Number",
    "value": 150.0
  },
  "nonCodedRestrictions": {
    "type": "Text",
    "value": "None beyond those listed in the authorisation decision."
  },
  "numberOfToilet": {
    "type": "Number",
    "value": 2
  },
  "operationalMassNormalPayload": {
    "type": "Number",
    "value": 48500
  },
  "operationalMassWorkingOrder": {
    "type": "Number",
    "value": 42500
  },
  "parkingBrakeMaximumGradient": {
    "type": "Number",
    "value": 35.0
  },
  "passByNoiseLevel": {
    "type": "Number",
    "value": 82.0
  },
  "permissiblePayloadForLineCategory": {
    "type": "StructuredValue",
    "value": {
      "forLineCategory": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
      "permissiblePayloadMass": 6000.0
    }
  },
  "portableBoardingAids": {
    "type": "Text",
    "value": "Manual ramp available on request"
  },
  "previousVehicleType": {
    "type": "URL",
    "value": "urn:ngsi-ld:VehicleType:vt-fictorail-x40"
  },
  "prioritySeat": {
    "type": "Text",
    "value": "4"
  },
  "prmAccessibleToilet": {
    "type": "Number",
    "value": 1
  },
  "protectionLegacySystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00"
  },
  "protectionLegacySystemComment": {
    "type": "Text",
    "value": "No Class B train protection installed"
  },
  "radioSwitchOverSpecialCondition": {
    "type": "Text",
    "value": "Manual switch-over at national border, driver-initiated"
  },
  "railInclination": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/rail-inclinations/0"
  },
  "safeConsistLengthInformationNecessary": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/safe-consist-length/00"
  },
  "sleepingPlace": {
    "type": "Text",
    "value": "0"
  },
  "snowIceHailConditions": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/ice-conditions/Nominal"
  },
  "startingNoiseLevel": {
    "type": "Number",
    "value": 82.0
  },
  "staticAxleLoadExceptionalPayload": {
    "type": "Number",
    "value": 22.5
  },
  "staticAxleLoadNormalPayload": {
    "type": "Number",
    "value": 22.5
  },
  "staticAxleLoadWorkingOrder": {
    "type": "Number",
    "value": 10.0
  },
  "stationaryNoiseLevel": {
    "type": "Number",
    "value": 65.0
  },
  "supportedPlatformHeight": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/platform-heights/40"
  },
  "temperatureRange": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/temperature-ranges/10"
  },
  "thermalCapacityDistance": {
    "type": "Number",
    "value": 26.0
  },
  "thermalCapacityGradient": {
    "type": "Number",
    "value": 21.0
  },
  "thermalCapacitySpeed": {
    "type": "Number",
    "value": 160.0
  },
  "thermalCapacityTSIReference": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/thermal-capacity/eratv/Reference_case_60_km_h_21_mm_m_45_min"
  },
  "thermalCapacityTime": {
    "type": "Number",
    "value": 900.0
  },
  "totalVehicleMass": {
    "type": "Number",
    "value": 84000
  },
  "trainControlSwitchOverSpecialCondition": {
    "type": "Text",
    "value": "Automatic STM transition below 10 km/h"
  },
  "trainDetectionSystemType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/train-detection/10"
  },
  "typeVersionId": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/type-version-ids/eratv/10"
  },
  "typeVersionNumber": {
    "type": "Text",
    "value": "1"
  },
  "usesGroup555": {
    "type": "Boolean",
    "value": true
  },
  "vehicleCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/vehicle-types/1X"
  },
  "vehicleContactForce": {
    "type": "Number",
    "value": 90.0
  },
  "vehicleContactForceFormula": {
    "type": "Text",
    "value": "0.00097v + 70 (N), v in km/h"
  },
  "vehicleMaxSandingOutput": {
    "type": "Number",
    "value": 5.0
  },
  "vehicleSubCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/vehicle-types/1X"
  },
  "vehicleTypeCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/vehicle-types/1X"
  },
  "vehicleTypeManufacturer": {
    "type": "URL",
    "value": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "vehicleTypeNumber": {
    "type": "Text",
    "value": "0040000123456"
  },
  "vehicleTypePlatform": {
    "type": "Text",
    "value": "X40-PLATFORM"
  },
  "vehicleTypeSubCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/vehicle-types/CarCarrier"
  },
  "vehiclesComposingFixedFormation": {
    "type": "Number",
    "value": 4
  },
  "voiceGSMRNetwork": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gsmr-networks/10"
  },
  "voiceOperationalCommImpl": {
    "type": "Text",
    "value": "GSM-R voice, cab radio"
  },
  "voiceRadioCompatible": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/10"
  },
  "wagonDerailmentFunction": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/wagon-derailment-function/eratv/00"
  },
  "wheelSetGauge": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/nominal-track-gauges/30"
  },
  "wheelSetGaugeChangeoverFacility": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/1-435mm_1-668mm"
  },
  "wheelSetGaugeTransformationMethod": {
    "type": "Text",
    "value": "not applicable"
  },
  "wheelchairSleepingPlace": {
    "type": "Text",
    "value": "0"
  },
  "wheelchairSpace": {
    "type": "Text",
    "value": "2"
  }
}
```

</details>

#### VehicleType NGSI-LD key-values Example

Here is an example of a VehicleType in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleType:vt-fictorail-x40",
  "type": "VehicleType",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "alternativeTypeName": "Fictorail X40",
  "altitudeRange": "A1",
  "altitudeRangeDetail": 1000,
  "assessedCantDeficiency": 153,
  "atoCommunicationSystem": "http://data.europa.eu/949/concepts/ato-commsys/gsmr",
  "atoOnBoardImplementation": "Ato On Board Implementation",
  "atoSystemVersion": "http://data.europa.eu/949/concepts/ato-s-versions/0",
  "axleBearingConditionMonitoring": "http://data.europa.eu/949/concepts/axle-monitoring/eratv/Not_applicable_due_to_low_travelling_speed_acc_to_iDeBo_Assessment",
  "axleSpacing": "a=2500mm, b=2200mm, c=17500mm",
  "axleSpacingDistance": {
    "axleSpacingDistanceA": 2500.0,
    "axleSpacingDistanceB": 2200.0,
    "axleSpacingDistanceC": 17500.0,
    "axleSpacingExplanation": "Standard bogie spacing"
  },
  "boardingAids": "Integrated retractable step",
  "brakeWeightPercentage": "135",
  "certificate": "urn:ngsi-ld:EvidenceDocument:ed1",
  "compatibleWithLineCategory": "http://data.europa.eu/949/concepts/line-category/10",
  "configDependentParameter": "urn:ngsi-ld:VehicleTypeConfigParameterSet:vtcps1",
  "dangerousGoodsTankCode": "not applicable",
  "dataGSMRNetwork": "http://data.europa.eu/949/concepts/gsmr-networks/10",
  "dataRadioCompatible": "http://data.europa.eu/949/concepts/radio-system-compatibilities-data/10",
  "designMassExceptionalPayload": 52000,
  "designMassNormalPayload": 48000,
  "designMassWorkingOrder": 42000,
  "drivingCabs": 2,
  "endCouplingType": "http://data.europa.eu/949/concepts/end-coupling-type/eratv/1-mn-according-to-en-15566-a1-article-4-1",
  "energySupplySystem": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10",
  "etcsBaseline": "http://data.europa.eu/949/concepts/etcs-baselines/00",
  "etcsBaselineCompatibility": "http://data.europa.eu/949/concepts/etcs-baseline-compatibility/Baseline3Release2",
  "etcsDataCommApp": "GSM-R packet radio",
  "etcsEquipmentOnBoardLevel": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1",
  "etcsInfill": "http://data.europa.eu/949/concepts/etcs-infills/10",
  "etcsNationalApplications": "None",
  "etcsOnBoardImplementation": "ETCS Baseline 3 Release 2 on-board unit",
  "etcsOnboardSystemVersions": "http://data.europa.eu/949/concepts/etcs-m-versions/00",
  "etcsSystemCompatibility": "http://data.europa.eu/949/concepts/etcs-system-compatibilities/10",
  "fireSafetyCategory": "http://data.europa.eu/949/concepts/rolling-stock-fire/10",
  "fixedSeats": "80 to 84",
  "gaugingProfile": "http://data.europa.eu/949/concepts/gaugings/10",
  "gsmRRadioDataCommunication": "http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Decision_2006_860_EC_Set_1",
  "gsmRSetsInDrivingCab": 2,
  "gsmRVersion": "http://data.europa.eu/949/concepts/gsmr-versions/00",
  "hasBrakingPerformance": {
    "serviceBrakingProfile": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
    "withBrakedMass": 56700.0,
    "withBrakedMassPercentage": 135.0
  },
  "hasCantDefficiencyCompensation": true,
  "hasCantDeficiencyCompensation": true,
  "hasCurrentLimitation": true,
  "hasEddyCurrentBrake": true,
  "hasEddyCurrentBrakePrevention": true,
  "hasFerromagneticWheelMaterial": true,
  "hasFlangeLubrication": true,
  "hasLubricationDevicePrevention": true,
  "hasMagneticBrake": true,
  "hasMagneticBrakePrevention": true,
  "hasMandatoryParkingBrake": true,
  "hasOnboardDerailmentFunction": true,
  "hasParkingBrake": true,
  "hasRegenerativeBrake": true,
  "hasRegenerativeBrakePrevention": true,
  "hasSandingPrevention": true,
  "hasShuntingRestrictions": true,
  "hasSignalProcessingDerailmentFunction": true,
  "hasTrainIntegrityConfirmation": true,
  "hasWheelSlideProtectionSystem": true,
  "includedVersionsVariant": "10",
  "isPassByNoiseMeasuredUnderReferenceConditions": true,
  "isTransportableOnFerry": true,
  "legacyRadioSystem": "http://data.europa.eu/949/concepts/legacy-radio-systems/01",
  "legacyRadioSystemComment": "No Class B radio installed",
  "lengthOfVehicle": 25.0,
  "loadingPlatformHeight": 1200,
  "manufacturingCountry": "http://data.europa.eu/949/concepts/manufacturing-country/FR",
  "massPerWheel": 850.0,
  "maxDistConsecutiveAxle": 17500,
  "maxFlangeHeight": 36.0,
  "maxLengthVehicleNose": 4200,
  "maximumAverageDeceleration": 1.15,
  "maximumBrakeThermalEnergyCapacity": 3600.0,
  "maximumContactWireHeight": 760.0,
  "maximumDesignSpeed": 160.0,
  "maximumLocomotivesCoupled": 2,
  "minAxleLoad": 5.0,
  "minDistConsecutiveAxle": 1600,
  "minDistFirstLastAxle": 14200,
  "minFlangeHeight": 27.0,
  "minFlangeThickness": 22.0,
  "minInServiceWheelDiameter": 760,
  "minRimWidth": 133.0,
  "minWheelDiameter": 330,
  "minimumConcaveVerticalRadius": 500.0,
  "minimumConvexVerticalRadius": 1600.0,
  "minimumHorizontalRadius": 150.0,
  "nonCodedRestrictions": "None beyond those listed in the authorisation decision.",
  "numberOfToilet": 2,
  "operationalMassNormalPayload": 48500,
  "operationalMassWorkingOrder": 42500,
  "parkingBrakeMaximumGradient": 35.0,
  "passByNoiseLevel": 82.0,
  "permissiblePayloadForLineCategory": {
    "forLineCategory": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
    "permissiblePayloadMass": 6000.0
  },
  "portableBoardingAids": "Manual ramp available on request",
  "previousVehicleType": "urn:ngsi-ld:VehicleType:vt-fictorail-x40",
  "prioritySeat": "4",
  "prmAccessibleToilet": 1,
  "protectionLegacySystem": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00",
  "protectionLegacySystemComment": "No Class B train protection installed",
  "radioSwitchOverSpecialCondition": "Manual switch-over at national border, driver-initiated",
  "railInclination": "http://data.europa.eu/949/concepts/rail-inclinations/0",
  "safeConsistLengthInformationNecessary": "http://data.europa.eu/949/concepts/safe-consist-length/00",
  "sleepingPlace": "0",
  "snowIceHailConditions": "http://data.europa.eu/949/concepts/ice-conditions/Nominal",
  "startingNoiseLevel": 82.0,
  "staticAxleLoadExceptionalPayload": 22.5,
  "staticAxleLoadNormalPayload": 22.5,
  "staticAxleLoadWorkingOrder": 10.0,
  "stationaryNoiseLevel": 65.0,
  "supportedPlatformHeight": "http://data.europa.eu/949/concepts/platform-heights/40",
  "temperatureRange": "http://data.europa.eu/949/concepts/temperature-ranges/10",
  "thermalCapacityDistance": 26.0,
  "thermalCapacityGradient": 21.0,
  "thermalCapacitySpeed": 160.0,
  "thermalCapacityTSIReference": "http://data.europa.eu/949/concepts/thermal-capacity/eratv/Reference_case_60_km_h_21_mm_m_45_min",
  "thermalCapacityTime": 900.0,
  "totalVehicleMass": 84000,
  "trainControlSwitchOverSpecialCondition": "Automatic STM transition below 10 km/h",
  "trainDetectionSystemType": "http://data.europa.eu/949/concepts/train-detection/10",
  "typeVersionId": "http://data.europa.eu/949/concepts/type-version-ids/eratv/10",
  "typeVersionNumber": "1",
  "usesGroup555": true,
  "vehicleCategory": "http://data.europa.eu/949/concepts/vehicle-types/1X",
  "vehicleContactForce": 90.0,
  "vehicleContactForceFormula": "0.00097v + 70 (N), v in km/h",
  "vehicleMaxSandingOutput": 5.0,
  "vehicleSubCategory": "http://data.europa.eu/949/concepts/vehicle-types/1X",
  "vehicleTypeCategory": "http://data.europa.eu/949/concepts/vehicle-types/1X",
  "vehicleTypeManufacturer": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "vehicleTypeNumber": "0040000123456",
  "vehicleTypePlatform": "X40-PLATFORM",
  "vehicleTypeSubCategory": "http://data.europa.eu/949/concepts/vehicle-types/CarCarrier",
  "vehiclesComposingFixedFormation": 4,
  "voiceGSMRNetwork": "http://data.europa.eu/949/concepts/gsmr-networks/10",
  "voiceOperationalCommImpl": "GSM-R voice, cab radio",
  "voiceRadioCompatible": "http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/10",
  "wagonDerailmentFunction": "http://data.europa.eu/949/concepts/wagon-derailment-function/eratv/00",
  "wheelSetGauge": "http://data.europa.eu/949/concepts/nominal-track-gauges/30",
  "wheelSetGaugeChangeoverFacility": "http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/1-435mm_1-668mm",
  "wheelSetGaugeTransformationMethod": "not applicable",
  "wheelchairSleepingPlace": "0",
  "wheelchairSpace": "2",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleType/context.jsonld"
  ]
}
```

</details>

#### VehicleType NGSI-LD normalized Example

Here is an example of a VehicleType in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleType:vt-fictorail-x40",
  "type": "VehicleType",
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
  "alternativeTypeName": {
    "type": "Property",
    "value": "Fictorail X40"
  },
  "altitudeRange": {
    "type": "Property",
    "value": "A1"
  },
  "altitudeRangeDetail": {
    "type": "Property",
    "value": 1000
  },
  "assessedCantDeficiency": {
    "type": "Property",
    "value": 153
  },
  "atoCommunicationSystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/ato-commsys/gsmr"
  },
  "atoOnBoardImplementation": {
    "type": "Property",
    "value": "Ato On Board Implementation"
  },
  "atoSystemVersion": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/ato-s-versions/0"
  },
  "axleBearingConditionMonitoring": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/axle-monitoring/eratv/Not_applicable_due_to_low_travelling_speed_acc_to_iDeBo_Assessment"
  },
  "axleSpacing": {
    "type": "Property",
    "value": "a=2500mm, b=2200mm, c=17500mm"
  },
  "axleSpacingDistance": {
    "type": "Property",
    "value": {
      "axleSpacingDistanceA": 2500.0,
      "axleSpacingDistanceB": 2200.0,
      "axleSpacingDistanceC": 17500.0,
      "axleSpacingExplanation": "Standard bogie spacing"
    }
  },
  "boardingAids": {
    "type": "Property",
    "value": "Integrated retractable step"
  },
  "brakeWeightPercentage": {
    "type": "Property",
    "value": "135"
  },
  "certificate": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EvidenceDocument:ed1"
  },
  "compatibleWithLineCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/line-category/10"
  },
  "configDependentParameter": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VehicleTypeConfigParameterSet:vtcps1"
  },
  "dangerousGoodsTankCode": {
    "type": "Property",
    "value": "not applicable"
  },
  "dataGSMRNetwork": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gsmr-networks/10"
  },
  "dataRadioCompatible": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/radio-system-compatibilities-data/10"
  },
  "designMassExceptionalPayload": {
    "type": "Property",
    "value": 52000
  },
  "designMassNormalPayload": {
    "type": "Property",
    "value": 48000
  },
  "designMassWorkingOrder": {
    "type": "Property",
    "value": 42000
  },
  "drivingCabs": {
    "type": "Property",
    "value": 2
  },
  "endCouplingType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/end-coupling-type/eratv/1-mn-according-to-en-15566-a1-article-4-1"
  },
  "energySupplySystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10"
  },
  "etcsBaseline": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-baselines/00"
  },
  "etcsBaselineCompatibility": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-baseline-compatibility/Baseline3Release2"
  },
  "etcsDataCommApp": {
    "type": "Property",
    "value": "GSM-R packet radio"
  },
  "etcsEquipmentOnBoardLevel": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1"
  },
  "etcsInfill": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-infills/10"
  },
  "etcsNationalApplications": {
    "type": "Property",
    "value": "None"
  },
  "etcsOnBoardImplementation": {
    "type": "Property",
    "value": "ETCS Baseline 3 Release 2 on-board unit"
  },
  "etcsOnboardSystemVersions": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-m-versions/00"
  },
  "etcsSystemCompatibility": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-system-compatibilities/10"
  },
  "fireSafetyCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/rolling-stock-fire/10"
  },
  "fixedSeats": {
    "type": "Property",
    "value": "80 to 84"
  },
  "gaugingProfile": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gaugings/10"
  },
  "gsmRRadioDataCommunication": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/Decision_2006_860_EC_Set_1"
  },
  "gsmRSetsInDrivingCab": {
    "type": "Property",
    "value": 2
  },
  "gsmRVersion": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gsmr-versions/00"
  },
  "hasBrakingPerformance": {
    "type": "Property",
    "value": {
      "serviceBrakingProfile": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
      "withBrakedMass": 56700.0,
      "withBrakedMassPercentage": 135.0
    }
  },
  "hasCantDefficiencyCompensation": {
    "type": "Property",
    "value": true
  },
  "hasCantDeficiencyCompensation": {
    "type": "Property",
    "value": true
  },
  "hasCurrentLimitation": {
    "type": "Property",
    "value": true
  },
  "hasEddyCurrentBrake": {
    "type": "Property",
    "value": true
  },
  "hasEddyCurrentBrakePrevention": {
    "type": "Property",
    "value": true
  },
  "hasFerromagneticWheelMaterial": {
    "type": "Property",
    "value": true
  },
  "hasFlangeLubrication": {
    "type": "Property",
    "value": true
  },
  "hasLubricationDevicePrevention": {
    "type": "Property",
    "value": true
  },
  "hasMagneticBrake": {
    "type": "Property",
    "value": true
  },
  "hasMagneticBrakePrevention": {
    "type": "Property",
    "value": true
  },
  "hasMandatoryParkingBrake": {
    "type": "Property",
    "value": true
  },
  "hasOnboardDerailmentFunction": {
    "type": "Property",
    "value": true
  },
  "hasParkingBrake": {
    "type": "Property",
    "value": true
  },
  "hasRegenerativeBrake": {
    "type": "Property",
    "value": true
  },
  "hasRegenerativeBrakePrevention": {
    "type": "Property",
    "value": true
  },
  "hasSandingPrevention": {
    "type": "Property",
    "value": true
  },
  "hasShuntingRestrictions": {
    "type": "Property",
    "value": true
  },
  "hasSignalProcessingDerailmentFunction": {
    "type": "Property",
    "value": true
  },
  "hasTrainIntegrityConfirmation": {
    "type": "Property",
    "value": true
  },
  "hasWheelSlideProtectionSystem": {
    "type": "Property",
    "value": true
  },
  "includedVersionsVariant": {
    "type": "Property",
    "value": "10"
  },
  "isPassByNoiseMeasuredUnderReferenceConditions": {
    "type": "Property",
    "value": true
  },
  "isTransportableOnFerry": {
    "type": "Property",
    "value": true
  },
  "legacyRadioSystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/legacy-radio-systems/01"
  },
  "legacyRadioSystemComment": {
    "type": "Property",
    "value": "No Class B radio installed"
  },
  "lengthOfVehicle": {
    "type": "Property",
    "value": 25.0
  },
  "loadingPlatformHeight": {
    "type": "Property",
    "value": 1200
  },
  "manufacturingCountry": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/manufacturing-country/FR"
  },
  "massPerWheel": {
    "type": "Property",
    "value": 850.0
  },
  "maxDistConsecutiveAxle": {
    "type": "Property",
    "value": 17500
  },
  "maxFlangeHeight": {
    "type": "Property",
    "value": 36.0
  },
  "maxLengthVehicleNose": {
    "type": "Property",
    "value": 4200
  },
  "maximumAverageDeceleration": {
    "type": "Property",
    "value": 1.15
  },
  "maximumBrakeThermalEnergyCapacity": {
    "type": "Property",
    "value": 3600.0
  },
  "maximumContactWireHeight": {
    "type": "Property",
    "value": 760.0
  },
  "maximumDesignSpeed": {
    "type": "Property",
    "value": 160.0
  },
  "maximumLocomotivesCoupled": {
    "type": "Property",
    "value": 2
  },
  "minAxleLoad": {
    "type": "Property",
    "value": 5.0
  },
  "minDistConsecutiveAxle": {
    "type": "Property",
    "value": 1600
  },
  "minDistFirstLastAxle": {
    "type": "Property",
    "value": 14200
  },
  "minFlangeHeight": {
    "type": "Property",
    "value": 27.0
  },
  "minFlangeThickness": {
    "type": "Property",
    "value": 22.0
  },
  "minInServiceWheelDiameter": {
    "type": "Property",
    "value": 760
  },
  "minRimWidth": {
    "type": "Property",
    "value": 133.0
  },
  "minWheelDiameter": {
    "type": "Property",
    "value": 330
  },
  "minimumConcaveVerticalRadius": {
    "type": "Property",
    "value": 500.0
  },
  "minimumConvexVerticalRadius": {
    "type": "Property",
    "value": 1600.0
  },
  "minimumHorizontalRadius": {
    "type": "Property",
    "value": 150.0
  },
  "nonCodedRestrictions": {
    "type": "Property",
    "value": "None beyond those listed in the authorisation decision."
  },
  "numberOfToilet": {
    "type": "Property",
    "value": 2
  },
  "operationalMassNormalPayload": {
    "type": "Property",
    "value": 48500
  },
  "operationalMassWorkingOrder": {
    "type": "Property",
    "value": 42500
  },
  "parkingBrakeMaximumGradient": {
    "type": "Property",
    "value": 35.0
  },
  "passByNoiseLevel": {
    "type": "Property",
    "value": 82.0
  },
  "permissiblePayloadForLineCategory": {
    "type": "Property",
    "value": {
      "forLineCategory": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
      "permissiblePayloadMass": 6000.0
    }
  },
  "portableBoardingAids": {
    "type": "Property",
    "value": "Manual ramp available on request"
  },
  "previousVehicleType": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VehicleType:vt-fictorail-x40"
  },
  "prioritySeat": {
    "type": "Property",
    "value": "4"
  },
  "prmAccessibleToilet": {
    "type": "Property",
    "value": 1
  },
  "protectionLegacySystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00"
  },
  "protectionLegacySystemComment": {
    "type": "Property",
    "value": "No Class B train protection installed"
  },
  "radioSwitchOverSpecialCondition": {
    "type": "Property",
    "value": "Manual switch-over at national border, driver-initiated"
  },
  "railInclination": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/rail-inclinations/0"
  },
  "safeConsistLengthInformationNecessary": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/safe-consist-length/00"
  },
  "sleepingPlace": {
    "type": "Property",
    "value": "0"
  },
  "snowIceHailConditions": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/ice-conditions/Nominal"
  },
  "startingNoiseLevel": {
    "type": "Property",
    "value": 82.0
  },
  "staticAxleLoadExceptionalPayload": {
    "type": "Property",
    "value": 22.5
  },
  "staticAxleLoadNormalPayload": {
    "type": "Property",
    "value": 22.5
  },
  "staticAxleLoadWorkingOrder": {
    "type": "Property",
    "value": 10.0
  },
  "stationaryNoiseLevel": {
    "type": "Property",
    "value": 65.0
  },
  "supportedPlatformHeight": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/platform-heights/40"
  },
  "temperatureRange": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/temperature-ranges/10"
  },
  "thermalCapacityDistance": {
    "type": "Property",
    "value": 26.0
  },
  "thermalCapacityGradient": {
    "type": "Property",
    "value": 21.0
  },
  "thermalCapacitySpeed": {
    "type": "Property",
    "value": 160.0
  },
  "thermalCapacityTSIReference": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/thermal-capacity/eratv/Reference_case_60_km_h_21_mm_m_45_min"
  },
  "thermalCapacityTime": {
    "type": "Property",
    "value": 900.0
  },
  "totalVehicleMass": {
    "type": "Property",
    "value": 84000
  },
  "trainControlSwitchOverSpecialCondition": {
    "type": "Property",
    "value": "Automatic STM transition below 10 km/h"
  },
  "trainDetectionSystemType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/train-detection/10"
  },
  "typeVersionId": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/type-version-ids/eratv/10"
  },
  "typeVersionNumber": {
    "type": "Property",
    "value": "1"
  },
  "usesGroup555": {
    "type": "Property",
    "value": true
  },
  "vehicleCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/vehicle-types/1X"
  },
  "vehicleContactForce": {
    "type": "Property",
    "value": 90.0
  },
  "vehicleContactForceFormula": {
    "type": "Property",
    "value": "0.00097v + 70 (N), v in km/h"
  },
  "vehicleMaxSandingOutput": {
    "type": "Property",
    "value": 5.0
  },
  "vehicleSubCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/vehicle-types/1X"
  },
  "vehicleTypeCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/vehicle-types/1X"
  },
  "vehicleTypeManufacturer": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "vehicleTypeNumber": {
    "type": "Property",
    "value": "0040000123456"
  },
  "vehicleTypePlatform": {
    "type": "Property",
    "value": "X40-PLATFORM"
  },
  "vehicleTypeSubCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/vehicle-types/CarCarrier"
  },
  "vehiclesComposingFixedFormation": {
    "type": "Property",
    "value": 4
  },
  "voiceGSMRNetwork": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gsmr-networks/10"
  },
  "voiceOperationalCommImpl": {
    "type": "Property",
    "value": "GSM-R voice, cab radio"
  },
  "voiceRadioCompatible": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/10"
  },
  "wagonDerailmentFunction": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/wagon-derailment-function/eratv/00"
  },
  "wheelSetGauge": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/nominal-track-gauges/30"
  },
  "wheelSetGaugeChangeoverFacility": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/1-435mm_1-668mm"
  },
  "wheelSetGaugeTransformationMethod": {
    "type": "Property",
    "value": "not applicable"
  },
  "wheelchairSleepingPlace": {
    "type": "Property",
    "value": "0"
  },
  "wheelchairSpace": {
    "type": "Property",
    "value": "2"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleType/context.jsonld"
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
