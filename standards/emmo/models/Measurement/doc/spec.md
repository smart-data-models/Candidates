<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Measurement
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An 'observation' that results in a quantitative comparison of a 'property' of an 'object' with a standard reference based on a well defined mesurement procedure. (EMMO 1.0.4 class Measurement, https://w3id.org/emmo#EMMO_463bcfda_867b_41d9_a967_211d4d437cfb. Entity type and attribute names are EMMO skos:prefLabels, verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Measurement'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasMeasuredObject[uri]`: Relates a measurement to the measured object (referent). Points to the entity that was measured (a Material or ManufacturedProduct entity). Model: [https://w3id.org/emmo#EMMO_ae081613_1d3a_49af_ba03_7195fcc9ebba](https://w3id.org/emmo#EMMO_ae081613_1d3a_49af_ba03_7195fcc9ebba)
- `hasDeterminedProperty[string]`: EMMO hasDeterminedProperty: the property determined by the measurement, given as the EMMO Quantity subclass (skos:prefLabel, verbatim). Model: [https://w3id.org/emmo#EMMO_802b7639_9498_4b47_ad45_1a087fe8fb85](https://w3id.org/emmo#EMMO_802b7639_9498_4b47_ad45_1a087fe8fb85)
- `hasDeterminedValue[object]`: EMMO hasDeterminedValue (range QuantityValue): the measured value, flattened to numberValue, hasMeasurementUnit and optionally standardUncertainty. Model: [https://w3id.org/emmo#EMMO_963b7cf2_3358_463e_86fa_2e8ef00704d9](https://w3id.org/emmo#EMMO_963b7cf2_3358_463e_86fa_2e8ef00704d9)
  - `numberValue[number]`: EMMO numberValue of the numerical part (hasNumericalPart) of the quantity value. Model: [https://w3id.org/emmo#EMMO_faf79f53_749d_40b2_807c_d34244c192f4](https://w3id.org/emmo#EMMO_faf79f53_749d_40b2_807c_d34244c192f4)
  - `hasMeasurementUnit[string]`: EMMO hasMeasurementUnit: the skos:prefLabel of the EMMO MeasurementUnit individual, verbatim (e.g. GigaPascal, KilogramPerCubicMetre, DegreeCelsius); 1609 unit individuals in EMMO 1.0.4, each resolving to https://w3id.org/emmo#&lt;label&gt; or an EMMO_ IRI. Model: [https://w3id.org/emmo#EMMO_bed1d005_b04e_4a90_94cf_02bc678a8569](https://w3id.org/emmo#EMMO_bed1d005_b04e_4a90_94cf_02bc678a8569)
  - `standardUncertainty[number]`: EMMO standardUncertainty, in the same unit as numberValue. Model: [https://w3id.org/emmo#EMMO_bba7f0f0_3707_42b9_b3fa_fd04610ef147](https://w3id.org/emmo#EMMO_bba7f0f0_3707_42b9_b3fa_fd04610ef147)
- `hasParticipant[array]`: The relation between a process and an object participating to it, i.e. that is relevant to the process itself. Points to the instruments used (ManufacturedProduct entities, typically emmoClass InspectionDevice). Model: [https://w3id.org/emmo#EMMO_ae2d1a96_bfa1_409a_a7d2_03d69e8a125a](https://w3id.org/emmo#EMMO_ae2d1a96_bfa1_409a_a7d2_03d69e8a125a)
- `hasAgent[uri]`: The relation within a process and an agent participant. Points to the agent (e.g. an Organization entity) that performed the measurement. Model: [https://w3id.org/emmo#EMMO_cd24eb82_a11c_4a31_96ea_32f870c5580a](https://w3id.org/emmo#EMMO_cd24eb82_a11c_4a31_96ea_32f870c5580a)
- `dateObserved[date-time]`: Not an EMMO term (Smart Data Models addition): when the measurement was made. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasDeterminedProperty`
- `hasDeterminedValue`
- `hasMeasuredObject`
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
Measurement:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Measurement
      description: NGSI-LD Entity type. It must be equal to 'Measurement'
      x-ngsi:
        type: Property
    name:
      type: string
      description: The name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    description:
      type: string
      description: A description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    hasMeasuredObject:
      type: string
      format: uri
      description: Relates a measurement to the measured object (referent). Points to the entity that was measured (a Material or ManufacturedProduct entity).
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_ae081613_1d3a_49af_ba03_7195fcc9ebba
    hasDeterminedProperty:
      type: string
      enum:
      - AbsoluteActivity
      - AbsoluteHumidity
      - AbsorbedDose
      - AbsorbedDoseRate
      - Acceleration
      - AcceptorDensity
      - AcousticQuantity
      - Action
      - ActiveEnergy
      - ActivePower
      - Activity
      - ActivityCoefficient
      - ActivityDensity
      - ActivityFactor
      - ActivityOfSolute
      - ActivityOfSolvent
      - Admittance
      - AffinityOfAChemicalReaction
      - AlphaDisintegrationEnergy
      - AmountConcentration
      - AmountFraction
      - AmountOfSubstance
      - Angle
      - AngularAcceleration
      - AngularDisplacement
      - AngularFrequency
      - AngularMeasure
      - AngularMomentum
      - AngularReciprocalLatticeVector
      - AngularVelocity
      - AngularWavenumber
      - ApparentPower
      - Area
      - AreaDensity
      - AtomicAndNuclearPhysicsQuantity
      - AtomicAttenuationCoefficient
      - AtomicMass
      - AtomicNumber
      - AtomicPhysicsCrossSection
      - AtomicScatteringFactor
      - Attenuation
      - AverageEnergyLossPerElementaryChargeProduced
      - AverageLogarithmicEnergyDecrement
      - AvogadroConstant
      - BaseQuantity
      - BetaDisintegrationEnergy
      - BindingFraction
      - BohrMagneton
      - BohrRadius
      - BoltzmannConstant
      - BraggAngle
      - BurgersVector
      - CanonicalPartitionFunction
      - Capacitance
      - CarrierLifetime
      - CatalyticActivity
      - CategorizedPhysicalQuantity
      - CelsiusTemperature
      - CentreOfMass
      - ChargeNumber
      - ChemicalCompositionQuantity
      - ChemicalPotential
      - CoefficientOfFriction
      - CoefficientOfHeatTransfer
      - CoefficientOfThermalExpansion
      - Coercivity
      - CoherenceLength
      - ComplexPower
      - Compressibility
      - ComptonWavelength
      - Concentration
      - CondensedMatterPhysicsQuantity
      - ConductanceForAlternatingCurrent
      - ConventionalProperty
      - CouplingFactor
      - CriticalTemperature
      - CubicExpansionCoefficient
      - CurieTemperature
      - CurrentLinkage
      - Curvature
      - CyclotronAngularFrequency
      - DampingCoefficient
      - DebyeAngularFrequency
      - DebyeAngularWavenumber
      - DebyeTemperature
      - DebyeWallerFactor
      - DecayConstant
      - Degenerency
      - DegreeOfDissociation
      - Density
      - DensityOfHeatFlowRate
      - DensityOfVibrationalStates
      - DerivedQuantity
      - DewPointTemperature
      - Diameter
      - DiffusionArea
      - DiffusionCoefficient
      - DiffusionCoefficientForFluenceRate
      - DiffusionCoefficientForParticleNumberDensity
      - DiffusionLength
      - DirectionAndEnergyDistributionOfCrossSection
      - DirectionDistributionOfCrossSection
      - Displacement
      - DisplacementCurrent
      - DisplacementCurrentDensity
      - DisplacementVector
      - DissociationConstant
      - Distance
      - DonorDensity
      - DoseEquivalent
      - DoseEquivalentQualityFactor
      - DoseEquivalentRate
      - DragCoefficient
      - DragForce
      - Duration
      - DynamicViscosity
      - EffectiveDiffusionCoefficient
      - EffectiveMass
      - ElectricCharge
      - ElectricChargeDensity
      - ElectricConductance
      - ElectricConductivity
      - ElectricCurrent
      - ElectricCurrentDensity
      - ElectricCurrentPhasor
      - ElectricDipoleMoment
      - ElectricFieldStrength
      - ElectricFlux
      - ElectricFluxDensity
      - ElectricImpedance
      - ElectricInductance
      - ElectricPolarization
      - ElectricPotential
      - ElectricReactance
      - ElectricResistance
      - ElectricResistivity
      - ElectricSusceptibility
      - ElectrolyticConductivity
      - ElectromagneticEnergyDensity
      - ElectromagneticQuantity
      - ElectronAffinity
      - ElectronCharge
      - ElectronDensity
      - ElectronMass
      - ElectronRadius
      - ElementaryCharge
      - Energy
      - EnergyDensityOfStates
      - EnergyDistributionOfCrossSection
      - EnergyFluence
      - EnergyFluenceRate
      - EnergyImparted
      - Enthalpy
      - Entropy
      - EquilibriumConstant
      - EquilibriumPositionVector
      - ExactConstant
      - ExchangeIntegral
      - Exposure
      - ExposureRate
      - Extensive
      - ExtentOfReaction
      - FastFissionFactor
      - FermiAnglularWavenumber
      - FermiEnergy
      - FermiTemperature
      - FineStructureConstant
      - Force
      - Frequency
      - Fugacity
      - FundamentalLatticeVector
      - FundamentalReciprocalLatticeVector
      - GFactor
      - GFactorOfNucleusOrNuclearParticle
      - GapEnergy
      - GaugePressure
      - GibbsEnergy
      - GrandCanonicalPartionFunction
      - GroupVelocity
      - GrueneisenParamter
      - GyromagneticRatio
      - GyromagneticRatioOfTheElectron
      - Gyroradius
      - HalfLife
      - HalfValueThickness
      - HallCoefficient
      - HartreeEnergy
      - Heat
      - HeatCapacity
      - HeatFlowRate
      - Height
      - HelmholtzEnergy
      - HoleDensity
      - HyperfineStructureQuantumNumber
      - HyperfineTransitionFrequencyOfCs
      - ISO80000Categorised
      - ISQBaseQuantity
      - ISQDerivedQuantity
      - ISQDimensionlessQuantity
      - Illuminance
      - InfiniteMultiplicationFactor
      - Intensity
      - Intensive
      - InternalConversionFactor
      - InternalEnergy
      - InternationalSystemOfQuantity
      - IntrinsicCarrierDensity
      - IonActivity
      - IonNumberDensity
      - IonTransportNumber
      - IonicStrength
      - IonizationEnergy
      - IsentropicCompressibility
      - IsentropicExponent
      - IsobaricHeatCapacity
      - IsochoricHeatCapacity
      - IsothermalCompressibility
      - JosephsonConstant
      - JouleThomsonCoefficient
      - Kerma
      - KermaRate
      - KinematicViscosity
      - KineticEnergy
      - KineticFrictionFactor
      - KineticFrictionForce
      - LandeFactor
      - LarmonAngularFrequency
      - LarmonFrequency
      - LatentHeat
      - LatentHeatOfPhaseTransition
      - LatticePlaneSpacing
      - LatticeVector
      - LeakageFactor
      - Length
      - Lethargy
      - LevelWidth
      - LightAndRadiationQuantity
      - LinearAttenuationCoefficient
      - LinearDensityOfElectricCharge
      - LinearElectricCurrentDensity
      - LinearEnergyTransfer
      - LinearExpansionCoefficient
      - LinearIonization
      - LinearMassDensity
      - LinkedFlux
      - LogarithmicDecrement
      - LondonPenetrationDepth
      - LongRangeOrderParameter
      - LorenzCoefficient
      - LossAngle
      - LossFactor
      - LowerCriticalMagneticFluxDensity
      - Luminance
      - LuminousEfficacyOf540THzRadiation
      - LuminousFlux
      - LuminousIntensity
      - MagneticDipoleMoment
      - MagneticFieldStrength
      - MagneticFlux
      - MagneticFluxDensity
      - MagneticMoment
      - MagneticPolarisation
      - MagneticQuantumNumber
      - MagneticReluctance
      - MagneticSusceptibility
      - MagneticTension
      - MagneticVectorPotential
      - Magnetization
      - MagnetomotiveForce
      - Mass
      - MassAttenuationCoefficient
      - MassChangeRate
      - MassConcentration
      - MassConcentrationOfWater
      - MassConcentrationOfWaterVapour
      - MassDefect
      - MassEnergyTransferCoefficient
      - MassExcess
      - MassFlow
      - MassFraction
      - MassFractionOfDryMatter
      - MassFractionOfWater
      - MassNumber
      - MassRatioOfWaterToDryMatter
      - MassieuFunction
      - MaximumBetaParticleEnergy
      - MaximumEfficiency
      - MeanDurationOfLife
      - MeanEnergyImparted
      - MeanFreePath
      - MeanFreePathOfElectrons
      - MeanFreePathOfPhonons
      - MeanLinearRange
      - MeanMassRange
      - MeasuredConstant
      - MeasuredProperty
      - MechanicalEfficiency
      - MechanicalQuantity
      - MetrologicalUncertainty
      - MicrocanonicalPartitionFunction
      - MigrationArea
      - MigrationLength
      - MixingRatio
      - Mobility
      - MobilityRatio
      - ModelledProperty
      - ModulusOfAdmittance
      - ModulusOfCompression
      - ModulusOfElasticity
      - ModulusOfImpedance
      - ModulusOfRigidity
      - Molality
      - MolarAttenuationCoefficient
      - MolarConductivity
      - MolarEnergy
      - MolarEnthalpy
      - MolarEntropy
      - MolarGasConstant
      - MolarGibbsEnergy
      - MolarHelmholtzEnergy
      - MolarInternalEnergy
      - MolarMass
      - MolarVolume
      - MolecularConcentration
      - MolecularPartitionFunction
      - MomentOfIntertia
      - Momentum
      - MultiplicationFactor
      - MutualInductance
      - NeelTemperature
      - NeutronNumber
      - NeutronYieldPerAbsorption
      - NeutronYieldPerFission
      - NewtonianConstantOfGravity
      - NonActivePower
      - NonLeakageProbability
      - NuclearMagneton
      - NuclearPrecessionAngularFrequency
      - NuclearQuadrupoleMoment
      - NuclearRadius
      - NuclearSpinQuantumNumber
      - NucleonNumber
      - NuclidicMass
      - NumberOfElements
      - NumberOfEntities
      - NumberOfTurnsInAWinding
      - ObjectiveProperty
      - OrbitalAngularMomentumQuantumNumber
      - OrdinalQuantity
      - OsmoticCoefficientOfSolvent
      - OsmoticPressure
      - OxidationNumber
      - PH
      - POH
      - PackingFraction
      - PartialPressure
      - ParticleConcentration
      - ParticleCurrentDensity
      - ParticleEmissionRate
      - ParticleFluence
      - ParticleFluenceRate
      - ParticleNumberDensity
      - ParticlePositionVector
      - ParticleSourceDensity
      - PathLength
      - PeltierCoefficient
      - PeriodDuration
      - Permeability
      - Permeance
      - Permittivity
      - PhaseAngle
      - PhaseCoefficient
      - PhaseDifference
      - PhaseSpeedOfElectromagneticWaves
      - PhaseVelocity
      - PhysicalConstant
      - PhysicalQuantity
      - PhysicalQuantiyByDefinition
      - PhysicoChemicalQuantity
      - PlanckConstant
      - PlanckFunction
      - PoissonNumber
      - Porosity
      - PositionVector
      - PotentialEnergy
      - Power
      - PowerFactor
      - PoyntingVector
      - Pressure
      - PressureCoefficient
      - PrincipalQuantumNumber
      - Probability
      - PropagationCoefficient
      - ProtonMass
      - PureNumberQuantity
      - QualityFactor
      - Quantity
      - QuantityByPhysicalNature
      - QuantityBySubjectivity
      - QuantumNumber
      - RadialDistance
      - RadiantEnergy
      - RadiantFlux
      - Radioactivity
      - Radius
      - RadiusOfCurvature
      - Rate
      - RatioOfSpecificHeatCapacities
      - RatioQuantity
      - ReactionEnergy
      - ReactivePower
      - ReactorTimeConstant
      - ReciprocalDuration
      - ReciprocalLength
      - ReciprocalVolume
      - RecombinationCoefficient
      - RefractiveIndex
      - RelativeHumidity
      - RelativeLinearStrain
      - RelativeMassConcentrationOfWaterVapour
      - RelativeMassDefect
      - RelativeMassDensity
      - RelativeMassExcess
      - RelativeMassFractionOfVapour
      - RelativePermeability
      - RelativePermittivity
      - RelativePressureCoefficient
      - RelativeVolumeStrain
      - RelaxationTime
      - ResidualResistivity
      - ResistanceToAlternativeCurrent
      - ResonanceEnergy
      - ResonanceEscapeProbability
      - RestEnergy
      - RestMass
      - RichardsonConstant
      - RollingResistance
      - RollingResistanceFactor
      - RotationalDisplacement
      - RotationalFrequency
      - RybergConstant
      - SIExactConstant
      - ScalarMagneticPotential
      - SecondAxialMomentOfArea
      - SecondPolarMomentOfArea
      - SectionModulus
      - SeebeckCoefficient
      - ShearStrain
      - ShortRangeOrderParameter
      - SlowingDownArea
      - SlowingDownDensity
      - SlowingDownLength
      - SolidAngle
      - Solubility
      - SolubilityProduct
      - SourceVoltage
      - SpaceAndTimeQuantity
      - SpecificActivity
      - SpecificEnergy
      - SpecificEnergyImparted
      - SpecificEnthalpy
      - SpecificEntropy
      - SpecificGasConstant
      - SpecificGibbsEnergy
      - SpecificHeatCapacity
      - SpecificHeatCapacityAtSaturatedVaporPressure
      - SpecificHelmholtzEnergy
      - SpecificInternalEnergy
      - SpecificVolume
      - Speed
      - SpeedOfLightInVacuum
      - Spin
      - SpinQuantumNumber
      - StandardAbsoluteActivityOfMixture
      - StandardAbsoluteActivityOfSolution
      - StandardAbsoluteActivityOfSolvent
      - StandardAmountConcentration
      - StandardChemicalPotential
      - StandardEquilibriumConstant
      - StandardizedPhysicalQuantity
      - StaticFrictionCoefficient
      - StaticFrictionForce
      - StatisticalWeightOfSubsystem
      - StoichiometricNumberOfSubstance
      - Strain
      - Stress
      - StructureFactor
      - SubjectiveProperty
      - SuperconductionTransitionTemperature
      - SuperconductorEnergyGap
      - SurfaceActivityDensity
      - SurfaceCoefficientOfHeatTransfer
      - SurfaceDensityOfElectricCharge
      - SurfaceMassDensity
      - SurfaceTension
      - Susceptance
      - ThermalConductance
      - ThermalConductivity
      - ThermalDiffusionFactor
      - ThermalDiffusionRatio
      - ThermalDiffusivity
      - ThermalInsulance
      - ThermalResistance
      - ThermalUtilizationFactor
      - ThermodynamicCriticalMagneticFluxDensity
      - ThermodynamicEfficiency
      - ThermodynamicGrueneisenParameter
      - ThermodynamicTemperature
      - ThermodynamicalQuantity
      - ThermoelectricVoltage
      - Thickness
      - ThomsonCoefficient
      - Time
      - TimeConstant
      - Torque
      - Tortuosity
      - TotalAngularMomentum
      - TotalAngularMomentumQuantumNumber
      - TotalCrossSection
      - TotalCurrent
      - TotalCurrentDensity
      - TotalIonization
      - TotalLinearStoppingPower
      - TotalMassStoppingPower
      - UnifiedAtomicMassConstant
      - UpperCriticalMagneticFluxDensity
      - VacuumElectricPermittivity
      - VacuumMagneticPermeability
      - Velocity
      - Vergence
      - Voltage
      - VoltagePhasor
      - Volume
      - VolumeFlowRate
      - VolumeFraction
      - VolumetricNumberDensity
      - VolumicCrossSection
      - VolumicTotalCrossSection
      - VonKlitzingConstant
      - WaveVector
      - Wavelength
      - Wavenumber
      - Weight
      - Width
      - Work
      - WorkFunction
      description: 'EMMO hasDeterminedProperty: the property determined by the measurement, given as the EMMO Quantity subclass (skos:prefLabel, verbatim).'
      x-ngsi:
        type: Property
        model: https://w3id.org/emmo#EMMO_802b7639_9498_4b47_ad45_1a087fe8fb85
    hasDeterminedValue:
      type: object
      properties:
        numberValue:
          type: number
          description: EMMO numberValue of the numerical part (hasNumericalPart) of the quantity value.
          x-ngsi:
            type: Property
            model: https://w3id.org/emmo#EMMO_faf79f53_749d_40b2_807c_d34244c192f4
        hasMeasurementUnit:
          type: string
          description: 'EMMO hasMeasurementUnit: the skos:prefLabel of the EMMO MeasurementUnit individual, verbatim (e.g. GigaPascal, KilogramPerCubicMetre, DegreeCelsius); 1609 unit individuals in EMMO 1.0.4, each resolving to https://w3id.org/emmo#<label> or an EMMO_ IRI.'
          x-ngsi:
            type: Property
            model: https://w3id.org/emmo#EMMO_bed1d005_b04e_4a90_94cf_02bc678a8569
        standardUncertainty:
          type: number
          description: EMMO standardUncertainty, in the same unit as numberValue.
          x-ngsi:
            type: Property
            model: https://w3id.org/emmo#EMMO_bba7f0f0_3707_42b9_b3fa_fd04610ef147
      required:
      - numberValue
      - hasMeasurementUnit
      description: 'EMMO hasDeterminedValue (range QuantityValue): the measured value, flattened to numberValue, hasMeasurementUnit and optionally standardUncertainty.'
      x-ngsi:
        type: Property
        model: https://w3id.org/emmo#EMMO_963b7cf2_3358_463e_86fa_2e8ef00704d9
    hasParticipant:
      type: array
      items:
        type: string
        format: uri
      description: The relation between a process and an object participating to it, i.e. that is relevant to the process itself. Points to the instruments used (ManufacturedProduct entities, typically emmoClass InspectionDevice).
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_ae2d1a96_bfa1_409a_a7d2_03d69e8a125a
    hasAgent:
      type: string
      format: uri
      description: The relation within a process and an agent participant. Points to the agent (e.g. an Organization entity) that performed the measurement.
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_cd24eb82_a11c_4a31_96ea_32f870c5580a
    dateObserved:
      type: string
      format: date-time
      description: 'Not an EMMO term (Smart Data Models addition): when the measurement was made.'
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
  type: object
  description: An 'observation' that results in a quantitative comparison of a 'property' of an 'object' with a standard reference based on a well defined mesurement procedure. (EMMO 1.0.4 class Measurement, https://w3id.org/emmo#EMMO_463bcfda_867b_41d9_a967_211d4d437cfb. Entity type and attribute names are EMMO skos:prefLabels, verbatim.)
  required:
  - id
  - type
  - hasMeasuredObject
  - hasDeterminedProperty
  - hasDeterminedValue
  x-version: 0.0.1
  x-model-tags: EMMO,Measurement,Characterisation,Metrology
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/emmo/models/Measurement/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Measurement NGSI-v2 key-values Example

Here is an example of a Measurement in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Measurement:tensile-test-000418-e",
  "type": "Measurement",
  "name": "Elastic modulus, tensile test on tube 000418",
  "hasMeasuredObject": "urn:ngsi-ld:ManufacturedProduct:tube-40x40x3-6061-000418",
  "hasDeterminedProperty": "ModulusOfElasticity",
  "hasDeterminedValue": {
    "numberValue": 68.2,
    "hasMeasurementUnit": "GigaPascal",
    "standardUncertainty": 0.9
  },
  "hasParticipant": [
    "urn:ngsi-ld:ManufacturedProduct:tensile-testing-machine-1"
  ],
  "hasAgent": "urn:ngsi-ld:Organization:example-test-laboratory",
  "dateObserved": "2026-11-11T09:20:00Z",
  "source": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo"
}
```

</details>

#### Measurement NGSI-v2 normalized Example

Here is an example of a Measurement in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Measurement:tensile-test-000418-e",
  "type": "Measurement",
  "name": {
    "type": "Text",
    "value": "Elastic modulus, tensile test on tube 000418"
  },
  "hasMeasuredObject": {
    "type": "URL",
    "value": "urn:ngsi-ld:ManufacturedProduct:tube-40x40x3-6061-000418"
  },
  "hasDeterminedProperty": {
    "type": "Text",
    "value": "ModulusOfElasticity"
  },
  "hasDeterminedValue": {
    "type": "StructuredValue",
    "value": {
      "numberValue": 68.2,
      "hasMeasurementUnit": "GigaPascal",
      "standardUncertainty": 0.9
    }
  },
  "hasParticipant": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ManufacturedProduct:tensile-testing-machine-1"
    ]
  },
  "hasAgent": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:example-test-laboratory"
  },
  "dateObserved": {
    "type": "DateTime",
    "value": "2026-11-11T09:20:00Z"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo"
  }
}
```

</details>

#### Measurement NGSI-LD key-values Example

Here is an example of a Measurement in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Measurement:tensile-test-000418-e",
  "type": "Measurement",
  "name": "Elastic modulus, tensile test on tube 000418",
  "hasMeasuredObject": "urn:ngsi-ld:ManufacturedProduct:tube-40x40x3-6061-000418",
  "hasDeterminedProperty": "ModulusOfElasticity",
  "hasDeterminedValue": {
    "numberValue": 68.2,
    "hasMeasurementUnit": "GigaPascal",
    "standardUncertainty": 0.9
  },
  "hasParticipant": [
    "urn:ngsi-ld:ManufacturedProduct:tensile-testing-machine-1"
  ],
  "hasAgent": "urn:ngsi-ld:Organization:example-test-laboratory",
  "dateObserved": "2026-11-11T09:20:00Z",
  "source": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/emmo/models/Measurement/context.jsonld"
  ]
}
```

</details>

#### Measurement NGSI-LD normalized Example

Here is an example of a Measurement in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Measurement:tensile-test-000418-e",
  "type": "Measurement",
  "name": {
    "type": "Property",
    "value": "Elastic modulus, tensile test on tube 000418"
  },
  "hasMeasuredObject": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ManufacturedProduct:tube-40x40x3-6061-000418"
  },
  "hasDeterminedProperty": {
    "type": "Property",
    "value": "ModulusOfElasticity"
  },
  "hasDeterminedValue": {
    "type": "Property",
    "value": {
      "numberValue": 68.2,
      "hasMeasurementUnit": "GigaPascal",
      "standardUncertainty": 0.9
    }
  },
  "hasParticipant": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ManufacturedProduct:tensile-testing-machine-1"
    ]
  },
  "hasAgent": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:example-test-laboratory"
  },
  "dateObserved": {
    "type": "Property",
    "value": "2026-11-11T09:20:00Z"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/emmo/models/Measurement/context.jsonld"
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
