<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Manufacturing
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The process of transforming precursor objects (e.g. raw materials) into a product by the use of manual labor, machinery or chemical/biological processes. (EMMO 1.0.4 class Manufacturing, https://w3id.org/emmo#EMMO_a4d66059_5dd3_4b90_b4cb_10960559441b. Entity type and attribute names are EMMO skos:prefLabels, verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Manufacturing'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `emmoClass[array]`: Not an EMMO term (Smart Data Models addition): the EMMO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Expresses rdf:type for the 131 classes of the EMMO Manufacturing branch (the root class and all its subclasses in EMMO 1.0.4); several values are allowed because EMMO classifies along independent axes (e.g. MaterialByType and MaterialByStructure).
- `hasInput[array]`: The relation between a process P that proper overlaps an item I, where the non-overlapping part of I causes P. Points to the Material or ManufacturedProduct entities that enter the process. Model: [https://w3id.org/emmo#EMMO_36e69413_8c59_4799_946c_10b05d266e22](https://w3id.org/emmo#EMMO_36e69413_8c59_4799_946c_10b05d266e22)
- `hasOutput[array]`: The relation between a process P that proper overlaps an item I, where the non-overlapping part of I is caused by P. Points to the Material entities that come out of the process. Model: [https://w3id.org/emmo#EMMO_c4bace1d_4db0_4cd3_87e9_18122bae2840](https://w3id.org/emmo#EMMO_c4bace1d_4db0_4cd3_87e9_18122bae2840)
- `hasManufacturedOutput[array]`: Points to the ManufacturedProduct entities that the process makes. Model: [https://w3id.org/emmo#EMMO_0e86a108_9d4d_4582_8126_f0c527d81901](https://w3id.org/emmo#EMMO_0e86a108_9d4d_4582_8126_f0c527d81901)
- `hasParticipant[array]`: The relation between a process and an object participating to it, i.e. that is relevant to the process itself. Points to ManufacturedProduct entities (typically emmoClass ManufacturingDevice) that take part in the process. Model: [https://w3id.org/emmo#EMMO_ae2d1a96_bfa1_409a_a7d2_03d69e8a125a](https://w3id.org/emmo#EMMO_ae2d1a96_bfa1_409a_a7d2_03d69e8a125a)
- `hasAgent[uri]`: The relation within a process and an agent participant. Points to the agent (e.g. an Organization entity in the Manufacturer role) that carries out the process. Model: [https://w3id.org/emmo#EMMO_cd24eb82_a11c_4a31_96ea_32f870c5580a](https://w3id.org/emmo#EMMO_cd24eb82_a11c_4a31_96ea_32f870c5580a)
- `hasSubProcess[array]`: The relation between a process and one of its process parts. Points to other Manufacturing entities that are sub-processes of this one. Model: [https://w3id.org/emmo#EMMO_d43af210_f854_4432_a891_ce3022e3b558](https://w3id.org/emmo#EMMO_d43af210_f854_4432_a891_ce3022e3b558)
- `hasProperty[array]`: EMMO hasProperty: A semiotic relation that connects a semiotic object to a property in a declaration process. Flattened: EMMO links the referent to a Quantity individual, which has a numerical part and a measurement unit; here each item gives the Quantity class, numberValue, hasMeasurementUnit and optionally standardUncertainty. Typical uses: process parameters such as temperature, duration or speed. Model: [https://w3id.org/emmo#EMMO_e1097637_70d2_4895_973f_2396f04fa204](https://w3id.org/emmo#EMMO_e1097637_70d2_4895_973f_2396f04fa204)
- `startDate[date-time]`: Not an EMMO term (Smart Data Models addition): when the process started. EMMO models time through temporal parts, not timestamps. Model: [https://schema.org/startDate](https://schema.org/startDate)
- `endDate[date-time]`: Not an EMMO term (Smart Data Models addition): when the process ended. Model: [https://schema.org/endDate](https://schema.org/endDate)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `emmoClass`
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
Manufacturing:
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
      - Manufacturing
      description: NGSI-LD Entity type. It must be equal to 'Manufacturing'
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
    emmoClass:
      type: array
      minItems: 1
      uniqueItems: true
      items:
        type: string
        enum:
        - 3DPrinting
        - Ablation
        - AdditiveManufacturing
        - Annealing
        - ArchetypeJoin
        - ArchetypeManufacturing
        - Assemblying
        - Bending
        - BlowMolding
        - Calendering
        - Casting
        - Cementing
        - CentrifugalCasting
        - CeramicSintering
        - ChipboardManufacturing
        - Cleaning
        - CoatingManufacturing
        - CompressiveForming
        - ConcreteOrPlasterPouring
        - ContinuousCasting
        - Cutting
        - DeepDrawing
        - DeepFreezing
        - DefinedEdgeCutting
        - DieCasting
        - DippingForms
        - Dismantling
        - DrawForming
        - DrawForms
        - Drilling
        - DropForging
        - ElectricCurrentAssistedSintering
        - ElectroSinterForging
        - ElectrolyticDeposition
        - Electroplating
        - Extrusion
        - FiberReinforcePlasticManufacturing
        - FiberboardManufacturing
        - Filling
        - FlameCutting
        - Flanging
        - FlexuralForming
        - Foaming
        - Folding
        - FormingBlasting
        - FormingFromChip
        - FormingFromGas
        - FormingFromIonised
        - FormingFromLiquid
        - FormingFromPlastic
        - FormingFromPowder
        - FormingFromPulp
        - FormingJoin
        - FreeForming
        - FromNotProperShapeToWorkPiece
        - FromWorkPIecetoWorkPiece
        - Galvanizing
        - Gluing
        - GravityCasting
        - GravitySintering
        - Grinding
        - GrowingCrystal
        - Hardening
        - HardeningByDrawing
        - HardeningByForging
        - HardeningByForming
        - HardeningByRolling
        - HeatTreatment
        - HotDipGalvanizing
        - InjectionMolding
        - InterferenceFitting
        - Irradiate
        - IsothermalConversion
        - JoinManufacturing
        - LaserCutting
        - LiquidPhaseSintering
        - LowPressureCasting
        - Machining
        - Magnetizing
        - Manufacturing
        - MaterialTreatment
        - MergingManufacturing
        - MetallicPowderSintering
        - MicrowaveSintering
        - Milling
        - Molds
        - Moulding
        - Nailing
        - Painting
        - PaperManufacturing
        - Peening
        - PermanentLiquidPhaseSintering
        - PhotochemicalProcesses
        - Planing
        - PlasmaCutting
        - PlasticModeling
        - PlasticSintering
        - PorcelainOrCeramicCasting
        - PowderCoating
        - PrecipitationHardening
        - Presses
        - Pressing
        - RapidPrototyping
        - ReactionSintering
        - ReshapeManufacturing
        - Riveting
        - Rolling
        - SandMolds
        - Sawing
        - Screwing
        - SeparateManufacturing
        - ShearCutting
        - ShearForming
        - Sintering
        - Soldering
        - SparkErosion
        - SparkPlasmaSintering
        - Tempering
        - TensileForming
        - ThermalCutting
        - ThermalSprayingForming
        - ThermochemicalTreatment
        - ThermomechanicalTreatment
        - TransferMolding
        - TransientLiquidPhaseSintering
        - UndefinedEdgeCutting
        - VaporDeposition
        - Welding
        - Widening
        - WorkpieceForming
        - WorkpieceManufacturing
      description: 'Not an EMMO term (Smart Data Models addition): the EMMO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Expresses rdf:type for the 131 classes of the EMMO Manufacturing branch (the root class and all its subclasses in EMMO 1.0.4); several values are allowed because EMMO classifies along independent axes (e.g. MaterialByType and MaterialByStructure).'
      x-ngsi:
        type: Property
    hasInput:
      type: array
      items:
        type: string
        format: uri
      description: The relation between a process P that proper overlaps an item I, where the non-overlapping part of I causes P. Points to the Material or ManufacturedProduct entities that enter the process.
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_36e69413_8c59_4799_946c_10b05d266e22
    hasOutput:
      type: array
      items:
        type: string
        format: uri
      description: The relation between a process P that proper overlaps an item I, where the non-overlapping part of I is caused by P. Points to the Material entities that come out of the process.
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_c4bace1d_4db0_4cd3_87e9_18122bae2840
    hasManufacturedOutput:
      type: array
      items:
        type: string
        format: uri
      description: Points to the ManufacturedProduct entities that the process makes.
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_0e86a108_9d4d_4582_8126_f0c527d81901
    hasParticipant:
      type: array
      items:
        type: string
        format: uri
      description: The relation between a process and an object participating to it, i.e. that is relevant to the process itself. Points to ManufacturedProduct entities (typically emmoClass ManufacturingDevice) that take part in the process.
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_ae2d1a96_bfa1_409a_a7d2_03d69e8a125a
    hasAgent:
      type: string
      format: uri
      description: The relation within a process and an agent participant. Points to the agent (e.g. an Organization entity in the Manufacturer role) that carries out the process.
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_cd24eb82_a11c_4a31_96ea_32f870c5580a
    hasSubProcess:
      type: array
      items:
        type: string
        format: uri
      description: The relation between a process and one of its process parts. Points to other Manufacturing entities that are sub-processes of this one.
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_d43af210_f854_4432_a891_ce3022e3b558
    hasProperty:
      type: array
      items:
        type: object
        properties:
          quantity:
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
            description: The EMMO Quantity subclass (skos:prefLabel, verbatim) that this value is an instance of, e.g. Density or ModulusOfElasticity.
            x-ngsi:
              type: Property
              model: https://w3id.org/emmo#EMMO_0650c031_42b6_4f0a_b62d_d88f071da6bf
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
        - quantity
        - numberValue
        - hasMeasurementUnit
      description: 'EMMO hasProperty: A semiotic relation that connects a semiotic object to a property in a declaration process. Flattened: EMMO links the referent to a Quantity individual, which has a numerical part and a measurement unit; here each item gives the Quantity class, numberValue, hasMeasurementUnit and optionally standardUncertainty. Typical uses: process parameters such as temperature, duration or speed.'
      x-ngsi:
        type: Property
        model: https://w3id.org/emmo#EMMO_e1097637_70d2_4895_973f_2396f04fa204
    startDate:
      type: string
      format: date-time
      description: 'Not an EMMO term (Smart Data Models addition): when the process started. EMMO models time through temporal parts, not timestamps.'
      x-ngsi:
        type: Property
        model: https://schema.org/startDate
    endDate:
      type: string
      format: date-time
      description: 'Not an EMMO term (Smart Data Models addition): when the process ended.'
      x-ngsi:
        type: Property
        model: https://schema.org/endDate
  type: object
  description: The process of transforming precursor objects (e.g. raw materials) into a product by the use of manual labor, machinery or chemical/biological processes. (EMMO 1.0.4 class Manufacturing, https://w3id.org/emmo#EMMO_a4d66059_5dd3_4b90_b4cb_10960559441b. Entity type and attribute names are EMMO skos:prefLabels, verbatim.)
  required:
  - id
  - type
  - emmoClass
  x-version: 0.0.1
  x-model-tags: EMMO,Manufacturing,DIN8580,MaterialsProcessing
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/emmo/models/Manufacturing/schema.json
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

#### Manufacturing NGSI-v2 key-values Example

Here is an example of a Manufacturing in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Manufacturing:extrusion-run-2026-1110-07",
  "type": "Manufacturing",
  "name": "Extrusion run 07, press 2",
  "description": "Hot direct extrusion of EN AW-6061 billets into a 40 x 40 x 3 mm square tube.",
  "emmoClass": [
    "Extrusion"
  ],
  "hasInput": [
    "urn:ngsi-ld:Material:en-aw-6061-billet-lot-24117"
  ],
  "hasManufacturedOutput": [
    "urn:ngsi-ld:ManufacturedProduct:tube-40x40x3-6061-000418"
  ],
  "hasParticipant": [
    "urn:ngsi-ld:ManufacturedProduct:extrusion-press-2"
  ],
  "hasAgent": "urn:ngsi-ld:Organization:example-extrusion-plant",
  "hasProperty": [
    {
      "quantity": "CelsiusTemperature",
      "numberValue": 480,
      "hasMeasurementUnit": "DegreeCelsius"
    },
    {
      "quantity": "Speed",
      "numberValue": 20,
      "hasMeasurementUnit": "MetrePerMinute"
    }
  ],
  "startDate": "2026-11-10T07:05:00Z",
  "endDate": "2026-11-10T07:41:00Z",
  "source": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo"
}
```

</details>

#### Manufacturing NGSI-v2 normalized Example

Here is an example of a Manufacturing in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Manufacturing:extrusion-run-2026-1110-07",
  "type": "Manufacturing",
  "name": {
    "type": "Text",
    "value": "Extrusion run 07, press 2"
  },
  "description": {
    "type": "Text",
    "value": "Hot direct extrusion of EN AW-6061 billets into a 40 x 40 x 3 mm square tube."
  },
  "emmoClass": {
    "type": "StructuredValue",
    "value": [
      "Extrusion"
    ]
  },
  "hasInput": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Material:en-aw-6061-billet-lot-24117"
    ]
  },
  "hasManufacturedOutput": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ManufacturedProduct:tube-40x40x3-6061-000418"
    ]
  },
  "hasParticipant": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ManufacturedProduct:extrusion-press-2"
    ]
  },
  "hasAgent": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:example-extrusion-plant"
  },
  "hasProperty": {
    "type": "StructuredValue",
    "value": [
      {
        "quantity": "CelsiusTemperature",
        "numberValue": 480,
        "hasMeasurementUnit": "DegreeCelsius"
      },
      {
        "quantity": "Speed",
        "numberValue": 20,
        "hasMeasurementUnit": "MetrePerMinute"
      }
    ]
  },
  "startDate": {
    "type": "DateTime",
    "value": "2026-11-10T07:05:00Z"
  },
  "endDate": {
    "type": "DateTime",
    "value": "2026-11-10T07:41:00Z"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo"
  }
}
```

</details>

#### Manufacturing NGSI-LD key-values Example

Here is an example of a Manufacturing in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Manufacturing:extrusion-run-2026-1110-07",
  "type": "Manufacturing",
  "name": "Extrusion run 07, press 2",
  "description": "Hot direct extrusion of EN AW-6061 billets into a 40 x 40 x 3 mm square tube.",
  "emmoClass": [
    "Extrusion"
  ],
  "hasInput": [
    "urn:ngsi-ld:Material:en-aw-6061-billet-lot-24117"
  ],
  "hasManufacturedOutput": [
    "urn:ngsi-ld:ManufacturedProduct:tube-40x40x3-6061-000418"
  ],
  "hasParticipant": [
    "urn:ngsi-ld:ManufacturedProduct:extrusion-press-2"
  ],
  "hasAgent": "urn:ngsi-ld:Organization:example-extrusion-plant",
  "hasProperty": [
    {
      "quantity": "CelsiusTemperature",
      "numberValue": 480,
      "hasMeasurementUnit": "DegreeCelsius"
    },
    {
      "quantity": "Speed",
      "numberValue": 20,
      "hasMeasurementUnit": "MetrePerMinute"
    }
  ],
  "startDate": "2026-11-10T07:05:00Z",
  "endDate": "2026-11-10T07:41:00Z",
  "source": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/emmo/models/Manufacturing/context.jsonld"
  ]
}
```

</details>

#### Manufacturing NGSI-LD normalized Example

Here is an example of a Manufacturing in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Manufacturing:extrusion-run-2026-1110-07",
  "type": "Manufacturing",
  "name": {
    "type": "Property",
    "value": "Extrusion run 07, press 2"
  },
  "description": {
    "type": "Property",
    "value": "Hot direct extrusion of EN AW-6061 billets into a 40 x 40 x 3 mm square tube."
  },
  "emmoClass": {
    "type": "Property",
    "value": [
      "Extrusion"
    ]
  },
  "hasInput": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Material:en-aw-6061-billet-lot-24117"
    ]
  },
  "hasManufacturedOutput": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ManufacturedProduct:tube-40x40x3-6061-000418"
    ]
  },
  "hasParticipant": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ManufacturedProduct:extrusion-press-2"
    ]
  },
  "hasAgent": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:example-extrusion-plant"
  },
  "hasProperty": {
    "type": "Property",
    "value": [
      {
        "quantity": "CelsiusTemperature",
        "numberValue": 480,
        "hasMeasurementUnit": "DegreeCelsius"
      },
      {
        "quantity": "Speed",
        "numberValue": 20,
        "hasMeasurementUnit": "MetrePerMinute"
      }
    ]
  },
  "startDate": {
    "type": "Property",
    "value": "2026-11-10T07:05:00Z"
  },
  "endDate": {
    "type": "Property",
    "value": "2026-11-10T07:41:00Z"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/emmo/models/Manufacturing/context.jsonld"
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
