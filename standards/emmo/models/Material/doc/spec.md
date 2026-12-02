<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Material
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The class of individuals standing for an amount of ordinary matter substance. (EMMO 1.0.4 class Material, https://w3id.org/emmo#EMMO_4207e895_8b83_4318_996a_72cfb32acd94. Entity type and attribute names are EMMO skos:prefLabels, verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Material'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `emmoClass[array]`: Not an EMMO term (Smart Data Models addition): the EMMO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Expresses rdf:type for the 22 classes of the EMMO Material branch (the root class and all its subclasses in EMMO 1.0.4); several values are allowed because EMMO classifies along independent axes (e.g. MaterialByType and MaterialByStructure).
- `hasProperty[array]`: EMMO hasProperty: A semiotic relation that connects a semiotic object to a property in a declaration process. Flattened: EMMO links the referent to a Quantity individual, which has a numerical part and a measurement unit; here each item gives the Quantity class, numberValue, hasMeasurementUnit and optionally standardUncertainty. Typical uses: density, elastic modulus, thermal conductivity. Model: [https://w3id.org/emmo#EMMO_e1097637_70d2_4895_973f_2396f04fa204](https://w3id.org/emmo#EMMO_e1097637_70d2_4895_973f_2396f04fa204)
- `hasChemicalComposition[array]`: EMMO hasChemicalComposition (domain Substance, range ChemicalComposition). A language construct that provides information about the consitutents of a substance and their fractions or amounts. Flattened: EMMO's ChemicalComposition has ChemicalSpecies parts (hasSpeciesPart); here each item gives one species and its fraction (MassFraction, AmountFraction or VolumeFraction). Model: [https://w3id.org/emmo#EMMO_51f426a6_af4a_4e91_a392_2b0bb635e2d5](https://w3id.org/emmo#EMMO_51f426a6_af4a_4e91_a392_2b0bb635e2d5)
- `isInputOf[array]`: Points to Manufacturing entities that take this material as input. Model: [https://w3id.org/emmo#EMMO_1494c1a9_00e1_40c2_a9cc_9bbf302a1cac](https://w3id.org/emmo#EMMO_1494c1a9_00e1_40c2_a9cc_9bbf302a1cac)
- `isOutputOf[array]`: Points to Manufacturing entities that produced this material. Model: [https://w3id.org/emmo#EMMO_2bb50428_568d_46e8_b8bf_59a4c5656461](https://w3id.org/emmo#EMMO_2bb50428_568d_46e8_b8bf_59a4c5656461)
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
Material:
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
      - Material
      description: NGSI-LD Entity type. It must be equal to 'Material'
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
        - AmorphousMaterial
        - ArtificialMaterial
        - CeramicMaterial
        - CompactMaterial
        - CompositeMaterial
        - Crystal
        - CrystallineMaterial
        - GranularMaterial
        - Material
        - MaterialByClassicalMaterialsScience
        - MaterialByCompactness
        - MaterialByForceResponse
        - MaterialByFunction
        - MaterialByOrigin
        - MaterialBySize
        - MaterialByStructure
        - MaterialByType
        - MetallicMaterial
        - NanoMaterial
        - NaturalMaterial
        - PolymericMaterial
        - Powder
      description: 'Not an EMMO term (Smart Data Models addition): the EMMO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Expresses rdf:type for the 22 classes of the EMMO Material branch (the root class and all its subclasses in EMMO 1.0.4); several values are allowed because EMMO classifies along independent axes (e.g. MaterialByType and MaterialByStructure).'
      x-ngsi:
        type: Property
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
      description: 'EMMO hasProperty: A semiotic relation that connects a semiotic object to a property in a declaration process. Flattened: EMMO links the referent to a Quantity individual, which has a numerical part and a measurement unit; here each item gives the Quantity class, numberValue, hasMeasurementUnit and optionally standardUncertainty. Typical uses: density, elastic modulus, thermal conductivity.'
      x-ngsi:
        type: Property
        model: https://w3id.org/emmo#EMMO_e1097637_70d2_4895_973f_2396f04fa204
    hasChemicalComposition:
      type: array
      items:
        type: object
        properties:
          hasSpeciesPart:
            type: string
            description: 'EMMO hasSpeciesPart: the chemical species of this part of the composition, as a chemical symbol or formula (e.g. Mg, SiO2).'
            x-ngsi:
              type: Property
              model: https://w3id.org/emmo#EMMO_18fdd2cd_4b0a_43a5_a938_66d8290a066c
          quantity:
            type: string
            enum:
            - MassFraction
            - AmountFraction
            - VolumeFraction
            description: The EMMO fraction quantity used for the share of the species.
            x-ngsi:
              type: Property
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
        required:
        - hasSpeciesPart
        - quantity
        - numberValue
        - hasMeasurementUnit
      description: 'EMMO hasChemicalComposition (domain Substance, range ChemicalComposition). A language construct that provides information about the consitutents of a substance and their fractions or amounts. Flattened: EMMO''s ChemicalComposition has ChemicalSpecies parts (hasSpeciesPart); here each item gives one species and its fraction (MassFraction, AmountFraction or VolumeFraction).'
      x-ngsi:
        type: Property
        model: https://w3id.org/emmo#EMMO_51f426a6_af4a_4e91_a392_2b0bb635e2d5
    isInputOf:
      type: array
      items:
        type: string
        format: uri
      description: Points to Manufacturing entities that take this material as input.
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_1494c1a9_00e1_40c2_a9cc_9bbf302a1cac
    isOutputOf:
      type: array
      items:
        type: string
        format: uri
      description: Points to Manufacturing entities that produced this material.
      x-ngsi:
        type: Relationship
        model: https://w3id.org/emmo#EMMO_2bb50428_568d_46e8_b8bf_59a4c5656461
  type: object
  description: The class of individuals standing for an amount of ordinary matter substance. (EMMO 1.0.4 class Material, https://w3id.org/emmo#EMMO_4207e895_8b83_4318_996a_72cfb32acd94. Entity type and attribute names are EMMO skos:prefLabels, verbatim.)
  required:
  - id
  - type
  - emmoClass
  x-version: 0.0.1
  x-model-tags: EMMO,Materials,MaterialsScience
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/emmo/models/Material/schema.json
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

#### Material NGSI-v2 key-values Example

Here is an example of a Material in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Material:en-aw-6061-billet-lot-24117",
  "type": "Material",
  "name": "EN AW-6061 billet, lot 24117",
  "description": "Homogenised aluminium alloy EN AW-6061 extrusion billet, 178 mm diameter.",
  "emmoClass": [
    "MetallicMaterial",
    "CrystallineMaterial",
    "CompactMaterial",
    "ArtificialMaterial"
  ],
  "hasChemicalComposition": [
    {
      "hasSpeciesPart": "Al",
      "quantity": "MassFraction",
      "numberValue": 97.9,
      "hasMeasurementUnit": "Percent"
    },
    {
      "hasSpeciesPart": "Mg",
      "quantity": "MassFraction",
      "numberValue": 1.0,
      "hasMeasurementUnit": "Percent"
    },
    {
      "hasSpeciesPart": "Si",
      "quantity": "MassFraction",
      "numberValue": 0.6,
      "hasMeasurementUnit": "Percent"
    },
    {
      "hasSpeciesPart": "Cu",
      "quantity": "MassFraction",
      "numberValue": 0.28,
      "hasMeasurementUnit": "Percent"
    },
    {
      "hasSpeciesPart": "Cr",
      "quantity": "MassFraction",
      "numberValue": 0.2,
      "hasMeasurementUnit": "Percent"
    }
  ],
  "hasProperty": [
    {
      "quantity": "Density",
      "numberValue": 2700,
      "hasMeasurementUnit": "KilogramPerCubicMetre"
    },
    {
      "quantity": "ModulusOfElasticity",
      "numberValue": 68.9,
      "hasMeasurementUnit": "GigaPascal"
    },
    {
      "quantity": "ThermalConductivity",
      "numberValue": 167,
      "hasMeasurementUnit": "WattPerMetreKelvin"
    },
    {
      "quantity": "LinearExpansionCoefficient",
      "numberValue": 2.36e-05,
      "hasMeasurementUnit": "PerKelvin"
    }
  ],
  "isInputOf": [
    "urn:ngsi-ld:Manufacturing:extrusion-run-2026-1110-07"
  ],
  "source": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo",
  "dateCreated": "2026-11-10T06:30:00Z"
}
```

</details>

#### Material NGSI-v2 normalized Example

Here is an example of a Material in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Material:en-aw-6061-billet-lot-24117",
  "type": "Material",
  "name": {
    "type": "Text",
    "value": "EN AW-6061 billet, lot 24117"
  },
  "description": {
    "type": "Text",
    "value": "Homogenised aluminium alloy EN AW-6061 extrusion billet, 178 mm diameter."
  },
  "emmoClass": {
    "type": "StructuredValue",
    "value": [
      "MetallicMaterial",
      "CrystallineMaterial",
      "CompactMaterial",
      "ArtificialMaterial"
    ]
  },
  "hasChemicalComposition": {
    "type": "StructuredValue",
    "value": [
      {
        "hasSpeciesPart": "Al",
        "quantity": "MassFraction",
        "numberValue": 97.9,
        "hasMeasurementUnit": "Percent"
      },
      {
        "hasSpeciesPart": "Mg",
        "quantity": "MassFraction",
        "numberValue": 1.0,
        "hasMeasurementUnit": "Percent"
      },
      {
        "hasSpeciesPart": "Si",
        "quantity": "MassFraction",
        "numberValue": 0.6,
        "hasMeasurementUnit": "Percent"
      },
      {
        "hasSpeciesPart": "Cu",
        "quantity": "MassFraction",
        "numberValue": 0.28,
        "hasMeasurementUnit": "Percent"
      },
      {
        "hasSpeciesPart": "Cr",
        "quantity": "MassFraction",
        "numberValue": 0.2,
        "hasMeasurementUnit": "Percent"
      }
    ]
  },
  "hasProperty": {
    "type": "StructuredValue",
    "value": [
      {
        "quantity": "Density",
        "numberValue": 2700,
        "hasMeasurementUnit": "KilogramPerCubicMetre"
      },
      {
        "quantity": "ModulusOfElasticity",
        "numberValue": 68.9,
        "hasMeasurementUnit": "GigaPascal"
      },
      {
        "quantity": "ThermalConductivity",
        "numberValue": 167,
        "hasMeasurementUnit": "WattPerMetreKelvin"
      },
      {
        "quantity": "LinearExpansionCoefficient",
        "numberValue": 2.36e-05,
        "hasMeasurementUnit": "PerKelvin"
      }
    ]
  },
  "isInputOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Manufacturing:extrusion-run-2026-1110-07"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-11-10T06:30:00Z"
  }
}
```

</details>

#### Material NGSI-LD key-values Example

Here is an example of a Material in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Material:en-aw-6061-billet-lot-24117",
  "type": "Material",
  "name": "EN AW-6061 billet, lot 24117",
  "description": "Homogenised aluminium alloy EN AW-6061 extrusion billet, 178 mm diameter.",
  "emmoClass": [
    "MetallicMaterial",
    "CrystallineMaterial",
    "CompactMaterial",
    "ArtificialMaterial"
  ],
  "hasChemicalComposition": [
    {
      "hasSpeciesPart": "Al",
      "quantity": "MassFraction",
      "numberValue": 97.9,
      "hasMeasurementUnit": "Percent"
    },
    {
      "hasSpeciesPart": "Mg",
      "quantity": "MassFraction",
      "numberValue": 1.0,
      "hasMeasurementUnit": "Percent"
    },
    {
      "hasSpeciesPart": "Si",
      "quantity": "MassFraction",
      "numberValue": 0.6,
      "hasMeasurementUnit": "Percent"
    },
    {
      "hasSpeciesPart": "Cu",
      "quantity": "MassFraction",
      "numberValue": 0.28,
      "hasMeasurementUnit": "Percent"
    },
    {
      "hasSpeciesPart": "Cr",
      "quantity": "MassFraction",
      "numberValue": 0.2,
      "hasMeasurementUnit": "Percent"
    }
  ],
  "hasProperty": [
    {
      "quantity": "Density",
      "numberValue": 2700,
      "hasMeasurementUnit": "KilogramPerCubicMetre"
    },
    {
      "quantity": "ModulusOfElasticity",
      "numberValue": 68.9,
      "hasMeasurementUnit": "GigaPascal"
    },
    {
      "quantity": "ThermalConductivity",
      "numberValue": 167,
      "hasMeasurementUnit": "WattPerMetreKelvin"
    },
    {
      "quantity": "LinearExpansionCoefficient",
      "numberValue": 2.36e-05,
      "hasMeasurementUnit": "PerKelvin"
    }
  ],
  "isInputOf": [
    "urn:ngsi-ld:Manufacturing:extrusion-run-2026-1110-07"
  ],
  "source": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo",
  "dateCreated": "2026-11-10T06:30:00Z",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/emmo/models/Material/context.jsonld"
  ]
}
```

</details>

#### Material NGSI-LD normalized Example

Here is an example of a Material in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Material:en-aw-6061-billet-lot-24117",
  "type": "Material",
  "name": {
    "type": "Property",
    "value": "EN AW-6061 billet, lot 24117"
  },
  "description": {
    "type": "Property",
    "value": "Homogenised aluminium alloy EN AW-6061 extrusion billet, 178 mm diameter."
  },
  "emmoClass": {
    "type": "Property",
    "value": [
      "MetallicMaterial",
      "CrystallineMaterial",
      "CompactMaterial",
      "ArtificialMaterial"
    ]
  },
  "hasChemicalComposition": {
    "type": "Property",
    "value": [
      {
        "hasSpeciesPart": "Al",
        "quantity": "MassFraction",
        "numberValue": 97.9,
        "hasMeasurementUnit": "Percent"
      },
      {
        "hasSpeciesPart": "Mg",
        "quantity": "MassFraction",
        "numberValue": 1.0,
        "hasMeasurementUnit": "Percent"
      },
      {
        "hasSpeciesPart": "Si",
        "quantity": "MassFraction",
        "numberValue": 0.6,
        "hasMeasurementUnit": "Percent"
      },
      {
        "hasSpeciesPart": "Cu",
        "quantity": "MassFraction",
        "numberValue": 0.28,
        "hasMeasurementUnit": "Percent"
      },
      {
        "hasSpeciesPart": "Cr",
        "quantity": "MassFraction",
        "numberValue": 0.2,
        "hasMeasurementUnit": "Percent"
      }
    ]
  },
  "hasProperty": {
    "type": "Property",
    "value": [
      {
        "quantity": "Density",
        "numberValue": 2700,
        "hasMeasurementUnit": "KilogramPerCubicMetre"
      },
      {
        "quantity": "ModulusOfElasticity",
        "numberValue": 68.9,
        "hasMeasurementUnit": "GigaPascal"
      },
      {
        "quantity": "ThermalConductivity",
        "numberValue": 167,
        "hasMeasurementUnit": "WattPerMetreKelvin"
      },
      {
        "quantity": "LinearExpansionCoefficient",
        "numberValue": 2.36e-05,
        "hasMeasurementUnit": "PerKelvin"
      }
    ]
  },
  "isInputOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Manufacturing:extrusion-run-2026-1110-07"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (not EMMO data; EMMO has no instance data). Alloy property values are typical published values for EN AW-6061 aluminium alloy. Classes, relations and units from EMMO 1.0.4, CC-BY-4.0, EMMC ASBL, w3id.org/emmo"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-11-10T06:30:00Z"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/emmo/models/Material/context.jsonld"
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
