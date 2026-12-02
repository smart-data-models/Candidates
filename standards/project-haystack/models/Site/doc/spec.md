<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Site
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/AFL-3.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Site is a geographic location of the built environment. Typically site maps to one building with its own unique street address. See the Haystack 'Sites' chapter chapter. (Project Haystack 4.0.0 entity 'site', Xeto spec ph::Site. Tag names verbatim; marker tags in hasTag.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Stands for the Haystack 'id' Ref tag.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Site'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasTag[array]`: The marker tags of the entity, verbatim Haystack tag names, as Haystack's own RDF export encodes markers (ph:hasTag). Must contain 'site'. It carries the entity subtype markers (e.g. site), the options chosen for Haystack choices and any other marker such as his, cur, writable or hvac. Values expand to the Haystack def IRIs in JSON-LD. Documentation: https://project-haystack.org/doc/docHaystack/Rdf#instances. Model: [https://project-haystack.org/def/ph/4.0.0#hasTag](https://project-haystack.org/def/ph/4.0.0#hasTag)
- `dis[string]`: Display name for an entity. See the Haystack 'Ontology' chapter chapter. Documentation: https://project-haystack.org/doc/lib-ph/dis. Model: [https://project-haystack.org/def/ph/4.0.0#dis](https://project-haystack.org/def/ph/4.0.0#dis)
- `area[number]`: Area of a shape or floor space. (Haystack Numbers carry their own unit; prefUnit ft², m². Smart Data Models fixes the SI unit.) Documentation: https://project-haystack.org/doc/lib-phIoT/area. Model: [https://project-haystack.org/def/phIoT/4.0.0#area](https://project-haystack.org/def/phIoT/4.0.0#area)
- `geoAddr[string]`: Free form street address. Best practice is to follow local norms for a postal address. Typically this string includes the 'geoStreet', 'geoCity', 'geoState' (in US), and 'geoPostalCode': Examples: 1600 Pennsylvania Avenue NW, Washington, DC 20500 10 Downing St, Westminster, London SW1A 2AA, United Kingdom Champ de Mars, 5 Avenue Anatole France, 75007 Paris, France. Documentation: https://project-haystack.org/doc/lib-ph/geoAddr. Model: [https://project-haystack.org/def/ph/4.0.0#geoAddr](https://project-haystack.org/def/ph/4.0.0#geoAddr)
- `geoCity[string]`: Geographic city or locality name. Documentation: https://project-haystack.org/doc/lib-ph/geoCity. Model: [https://project-haystack.org/def/ph/4.0.0#geoCity](https://project-haystack.org/def/ph/4.0.0#geoCity)
- `geoCoord[object]`: Geographic coordinate as 'C(latitude,longitude)'. Encoded as in Haystack JSON (Hayson): an object with lat and lng. Documentation: https://project-haystack.org/doc/lib-ph/geoCoord. Model: [https://project-haystack.org/def/ph/4.0.0#geoCoord](https://project-haystack.org/def/ph/4.0.0#geoCoord)
  - `lat[number]`: Latitude in decimal degrees.
  - `lng[number]`: Longitude in decimal degrees.
- `geoCountry[string]`: Geographic country as ISO 3166-1 two letter code. Values: AF: Afghanistan; AX: Aland Islands; AL: Albania; DZ: Algeria; AS: American Samoa; AD: Andorra; AO: Angola; AI: Anguilla; AQ: Antarctica; AG: Antigua and Barbuda; AR: Argentina; AM: Armenia; AW: Aruba; AU: Australia; AT: Austria; AZ: Azerbaijan; BS: Bahamas; BH: Bahrain; BD: Bangladesh; BB: Barbados; BY: Belarus; BE: Belgium; BZ: Belize; BJ: Benin; BM: Bermuda; BT: Bhutan; BO: Bolivia, Plurinational State of; BO: Bolivia; BA: Bosnia and Herzegovina; BA: Bosnia; BA: Herzegovina; BW: Botswana; BV: Bouvet Island; BR: Brazil; IO: British Indian Ocean Territory; BN: Brunei Darussalam; BG: Bulgaria; BF: Burkina Faso; BI: Burundi; KH: Cambodia; CM: Cameroon; CA: Canada; CV: Cape Verde; KY: Cayman Islands; CF: Central African Republic; TD: Chad; CL: Chile; CN: China; CX: Christmas Island; CC: Cocos (keeling) Islands; CC: Cocos; CO: Colombia; KM: Comoros; CG: Congo; CD: Congo, the Democratic Republic of the; CK: Cook Islands; CR: Costa Rica; CI: Cote D'ivoire; HR: Croatia; CU: Cuba; CY: Cyprus; CZ: Czech Republic; DK: Denmark; DJ: Djibouti; DM: Dominica; DO: Dominican Republic; EC: Ecuador; EG: Egypt; SV: El Salvador; GQ: Equatorial Guinea; ER: Eritrea; EE: Estonia; ET: Ethiopia; FK: Falkland Islands (malvinas); FK: Falkland Islands; FO: Faroe Islands; FJ: Fiji; FI: Finland; FR: France; GF: French Guiana; PF: French Polynesia; TF: French Southern Territories; GA: Gabon; GM: Gambia; GE: Georgia; DE: Germany; GH: Ghana; GI: Gibraltar; GR: Greece; GL: Greenland; GD: Grenada; GP: Guadeloupe; GU: Guam; GT: Guatemala; GG: Guernsey; GN: Guinea; GW: Guinea-bissau; GY: Guyana; HT: Haiti; HM: Heard Island and Mcdonald Islands; VA: Holy See (vatican City State); VA: Vatican; HN: Honduras; HK: Hong Kong; HU: Hungary; IS: Iceland; IN: India; ID: Indonesia; IR: Iran, Islamic Republic of; IR: Iran; IQ: Iraq; IE: Ireland; IM: Isle of Man; IL: Israel; IT: Italy; JM: Jamaica; JP: Japan; JE: Jersey; JO: Jordan; KZ: Kazakhstan; KE: Kenya; KI: Kiribati; KP: Korea, Democratic People's Republic of; KR: Korea, Republic of; KR: Korea; KW: Kuwait; KG: Kyrgyzstan; LA: Lao People's Democratic Republic; LA: Lao; LV: Latvia; LB: Lebanon; LS: Lesotho; LR: Liberia; LY: Libyan Arab Jamahiriya; LI: Liechtenstein; LT: Lithuania; LU: Luxembourg; MO: Macao; MK: Macedonia, the Former Yugoslav Republic of; MK: Macedonia; MG: Madagascar; MW: Malawi; MY: Malaysia; MV: Maldives; ML: Mali; MT: Malta; MH: Marshall Islands; MQ: Martinique; MR: Mauritania; MU: Mauritius; YT: Mayotte; MX: Mexico; FM: Micronesia, Federated States of; FM: Micronesia; MD: Moldova, Republic of; MD: Moldova; MC: Monaco; MN: Mongolia; ME: Montenegro; MS: Montserrat; MA: Morocco; MZ: Mozambique; MM: Myanmar; NA: Namibia; NR: Nauru; NP: Nepal; NL: Netherlands; AN: Netherlands Antilles; NC: New Caledonia; NZ: New Zealand; NI: Nicaragua; NE: Niger; NG: Nigeria; NU: Niue; NF: Norfolk Island; MP: Northern Mariana Islands; NO: Norway; OM: Oman; PK: Pakistan; PW: Palau; PS: Palestinian Territory, Occupied; PS: Palestine; PA: Panama; PG: Papua New Guinea; PY: Paraguay; PE: Peru; PH: Philippines; PN: Pitcairn; PL: Poland; PT: Portugal; PR: Puerto Rico; QA: Qatar; RE: Reunion; RO: Romania; RU: Russian Federation; RW: Rwanda; BL: Saint Barthelemy; SH: Saint Helena, Ascension and Tristan Da Cunha; SH: Saint Helena; KN: Saint Kitts and Nevis; LC: Saint Lucia; MF: Saint Martin; PM: Saint Pierre and Miquelon; VC: Saint Vincent and the Grenadines; WS: Samoa; SM: San Marino; ST: Sao Tome and Principe; SA: Saudi Arabia; SN: Senegal; RS: Serbia; SC: Seychelles; SL: Sierra Leone; SG: Singapore; SK: Slovakia; SI: Slovenia; SB: Solomon Islands; SO: Somalia; ZA: South Africa; GS: South Georgia and the South Sandwich Islands; ES: Spain; LK: Sri Lanka; SD: Sudan; SR: Suriname; SJ: Svalbard and Jan Mayen; SZ: Swaziland; SE: Sweden; CH: Switzerland; SY: Syrian Arab Republic; TW: Taiwan, Province of China; TW: Taiwan; TJ: Tajikistan; TZ: Tanzania, United Republic of; TZ: Tanzania; TH: Thailand; TL: Timor-leste; TG: Togo; TK: Tokelau; TO: Tonga; TT: Trinidad and Tobago; TN: Tunisia; TR: Turkey; TM: Turkmenistan; TC: Turks and Caicos Islands; TV: Tuvalu; UG: Uganda; UA: Ukraine; AE: United Arab Emirates; GB: United Kingdom; GB: England; GB: Britain; GB: Great Britain; US: United States; US: United States of America; US: USA; UM: United States Minor Outlying Islands; UY: Uruguay; UZ: Uzbekistan; VU: Vanuatu; EE: Vatican City State See Holy; VE: Venezuela, Bolivarian Republic of; VE: Venezuela; VN: Viet Nam; VG: Virgin Islands, British; VI: Virgin Islands, U.S.; WF: Wallis and Futuna; EH: Western Sahara; YE: Yemen; ZM: Zambia; ZW: Zimbabwe. Documentation: https://project-haystack.org/doc/lib-ph/geoCountry. Model: [https://project-haystack.org/def/ph/4.0.0#geoCountry](https://project-haystack.org/def/ph/4.0.0#geoCountry)
- `geoCounty[string]`: Geographic subdivision of US state. Documentation: https://project-haystack.org/doc/lib-ph/geoCounty. Model: [https://project-haystack.org/def/ph/4.0.0#geoCounty](https://project-haystack.org/def/ph/4.0.0#geoCounty)
- `geoElevation[number]`: Elevation above sea-level of the location. Documentation: https://project-haystack.org/doc/lib-ph/geoElevation. Model: [https://project-haystack.org/def/ph/4.0.0#geoElevation](https://project-haystack.org/def/ph/4.0.0#geoElevation)
- `geoPostalCode[string]`: Geographic postal code; for US this is a five digit zip code. Documentation: https://project-haystack.org/doc/lib-ph/geoPostalCode. Model: [https://project-haystack.org/def/ph/4.0.0#geoPostalCode](https://project-haystack.org/def/ph/4.0.0#geoPostalCode)
- `geoState[string]`: State or province name; for US this is two letter state code. May be used in other countries to model administrative area between the geoCity and geoCountry level. Values: AL: Alabama; AK: Alaska; AS: American Samoa; AZ: Arizona; AR: Arkansas; CA: California; CO: Colorado; CT: Connecticut; DE: Delaware; DC: District of Columbia; FM: Federated States of Micronesia; FL: Florida; GA: Georgia; GU: Guam; HI: Hawaii; ID: Idaho; IL: Illinois; IN: Indiana; IA: Iowa; KS: Kansas; KY: Kentucky; LA: Louisiana; ME: Maine; MH: Marshall Islands; MD: Maryland; MA: Massachusetts; MI: Michigan; MN: Minnesota; MS: Mississippi; MO: Missouri; MT: Montana; NE: Nebraska; NV: Nevada; NH: New Hampshire; NJ: New Jersey; NM: New Mexico; NY: New York; NC: North Carolina; ND: North Dakota; MP: Northern Mariana Islands; OH: Ohio; OK: Oklahoma; OR: Oregon; PW: Palau; PA: Pennsylvania; PR: Puerto Rico; RI: Rhode Island; SC: South Carolina; SD: South Dakota; TN: Tennessee; TX: Texas; UT: Utah; VA: Virginia; VI: Virgin Islands; VT: Vermont; WA: Washington; WV: West Virginia; WI: Wisconsin; WY: Wyoming. Documentation: https://project-haystack.org/doc/lib-ph/geoState. Model: [https://project-haystack.org/def/ph/4.0.0#geoState](https://project-haystack.org/def/ph/4.0.0#geoState)
- `geoStreet[string]`: Geographic street address and name. Documentation: https://project-haystack.org/doc/lib-ph/geoStreet. Model: [https://project-haystack.org/def/ph/4.0.0#geoStreet](https://project-haystack.org/def/ph/4.0.0#geoStreet)
- `primaryFunction[string]`: Primary function of building as US Energy Star key. Documentation: https://project-haystack.org/doc/lib-phIoT/primaryFunction. Model: [https://project-haystack.org/def/phIoT/4.0.0#primaryFunction](https://project-haystack.org/def/phIoT/4.0.0#primaryFunction)
- `tz[string]`: Timezone identifier from standard timezone database. Documentation: https://project-haystack.org/doc/lib-ph/tz. Model: [https://project-haystack.org/def/ph/4.0.0#tz](https://project-haystack.org/def/ph/4.0.0#tz)
- `weatherStationRef[uri]`: Reference to weather station for to use this entity. Points to a WeatherStation entity. Documentation: https://project-haystack.org/doc/lib-phIoT/weatherStationRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#weatherStationRef](https://project-haystack.org/def/phIoT/4.0.0#weatherStationRef)
- `yearBuilt[integer]`: Original year of construction as four digit year such as 1980. Documentation: https://project-haystack.org/doc/lib-phIoT/yearBuilt. Model: [https://project-haystack.org/def/phIoT/4.0.0#yearBuilt](https://project-haystack.org/def/phIoT/4.0.0#yearBuilt)
- `location[object]`: Geojson reference to the item. Not a Haystack tag (Smart Data Models addition): GeoJSON Point [longitude, latitude] built from geoCoord, so that NGSI-LD geo-queries work.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasTag`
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
Site:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity. Stands for the Haystack 'id' Ref tag.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Site
      description: NGSI-LD Entity type. It must be equal to 'Site'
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
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    hasTag:
      type: array
      minItems: 1
      uniqueItems: true
      items:
        type: string
        enum:
        - absorption
        - ac
        - accumulate
        - active
        - actuator
        - ahu
        - air
        - airCooling
        - airHandlingEquip
        - airQuality
        - airQualityZonePoints
        - airTerminalUnit
        - alarm
        - angle
        - apparent
        - ates
        - atesClosedLoop
        - atesDoublet
        - atesDoubletPaired
        - atesMono
        - atesUnidirectional
        - atmospheric
        - avg
        - bacnet
        - barometric
        - battery
        - biomass
        - biomassHeating
        - blowdown
        - bluetooth
        - boiler
        - branchSelector
        - bypass
        - cable
        - cav
        - centrifugal
        - ch2o
        - ch4
        - chilled
        - chilledBeam
        - chilledBeamZone
        - chilledWaterCooling
        - chiller
        - circ
        - circuit
        - cloudage
        - cmd
        - co
        - co2
        - co2e
        - coal
        - coalHeating
        - coap
        - coil
        - cold
        - coldDeck
        - compressor
        - computed
        - computedFromReciprocal
        - computedModel
        - computer
        - concentration
        - condensate
        - condenser
        - condenserClosedLoop
        - condenserCooling
        - condenserOpenLoop
        - conditioning
        - conduit
        - constantAirVolume
        - controller
        - controls
        - cool
        - cooling
        - coolingCoil
        - coolingOnly
        - coolingTower
        - crac
        - cur
        - current
        - dali
        - damper
        - dataCenter
        - daytime
        - dc
        - deadband
        - delta
        - demand
        - deprecated
        - design
        - dessicantDehumidifier
        - device
        - dewPoint
        - diesel
        - direction
        - directZone
        - discharge
        - dispenser
        - diverting
        - doas
        - docAssociations
        - docTaxonomy
        - domestic
        - dualDuct
        - duct
        - ductArea
        - dxCooling
        - dxHeating
        - economizer
        - economizing
        - effective
        - efficiency
        - elec
        - elecHeating
        - elevator
        - emission
        - enable
        - energy
        - entering
        - enthalpy
        - entity
        - equip
        - escalator
        - evaporator
        - evse
        - evseSession
        - exhaust
        - export
        - extraction
        - faceBypass
        - fan
        - fanPowered
        - fcu
        - feelsLike
        - filter
        - floor
        - flow
        - flowInverter
        - flue
        - fluid
        - flux
        - freezeStat
        - freq
        - ftp
        - fuelOil
        - fuelOilHeating
        - fumeHood
        - gas
        - gasoline
        - geoPlace
        - ground
        - haystack
        - header
        - heat
        - heatExchanger
        - heating
        - heatingCoil
        - heatingOnly
        - heatPump
        - heatRecovery
        - heatWheel
        - hfc
        - his
        - hisTotalized
        - hot
        - hotDeck
        - hotWaterHeating
        - http
        - humidifier
        - humidity
        - hvac
        - hvacMode
        - hvacZonePoints
        - ice
        - illuminance
        - imap
        - imbalance
        - import
        - indoorUnit
        - infiltration
        - inlet
        - input
        - intensity
        - irradiance
        - isolation
        - knx
        - laptop
        - leaving
        - level
        - light
        - lighting
        - lightingZonePoints
        - lineAvg
        - liquid
        - load
        - luminaire
        - luminance
        - luminous
        - magnitude
        - makeup
        - mandatory
        - marker
        - mau
        - max
        - mech
        - meter
        - min
        - mixed
        - mixing
        - ml
        - mlModel
        - mlVar
        - mobile
        - modbus
        - motor
        - movingWalkway
        - mqtt
        - multiZone
        - n2o
        - naturalGas
        - naturalGasHeating
        - net
        - network
        - networking
        - neutral
        - neutralDeck
        - nf3
        - nh3
        - no2
        - nodoc
        - noSideEffects
        - nosrc
        - notInherited
        - o2
        - o3
        - obix
        - occ
        - occupancy
        - occupants
        - occupied
        - openEnum
        - outdoorUnit
        - output
        - outside
        - panel
        - parallel
        - perimeterHeat
        - pf
        - pfc
        - pfDisplacement
        - pfDistortion
        - pfIec
        - pfIeee
        - pfTrue
        - phaseAvg
        - phenomenon
        - phone
        - pipe
        - plant
        - pm01
        - pm10
        - pm25
        - point
        - pointGroup
        - pop3
        - port
        - power
        - powerConverter
        - precipitation
        - pressure
        - pressureDependent
        - pressureIndependent
        - primaryLoop
        - process
        - propane
        - propaneHeating
        - protocol
        - pump
        - purge
        - quality
        - quantity
        - rack
        - radiantEquip
        - radiantFloor
        - radiator
        - rated
        - reactive
        - reciprocal
        - refrig
        - reheat
        - return
        - roof
        - room
        - rotaryScrew
        - router
        - rtu
        - run
        - secondaryLoop
        - sensor
        - series
        - server
        - serviceFactor
        - sf6
        - sim
        - simBaseline
        - simModel
        - simOperation
        - simOptimum
        - singleDuct
        - singlePhase
        - site
        - siteMeter
        - smtp
        - snmp
        - solar
        - solid
        - sox
        - sp
        - space
        - speed
        - splitPhase
        - standby
        - stateOfCharge
        - steam
        - steamHeating
        - submeter
        - substance
        - subterranean
        - switch
        - synthetic
        - syntheticModel
        - system
        - tablet
        - tank
        - temp
        - tertiaryLoop
        - thd
        - thermal
        - thermostat
        - threePhase
        - total
        - transient
        - transitive
        - tripleDuct
        - tvoc
        - twoPhase
        - unitVent
        - unocc
        - ups
        - valve
        - variableAirVolume
        - vav
        - vavZone
        - velocity
        - ventilation
        - verticalTransport
        - vfd
        - visibility
        - volt
        - volume
        - vrf
        - warm
        - water
        - waterCooling
        - weather
        - weatherCond
        - weatherStation
        - well
        - wetBulb
        - wind
        - wire
        - writable
        - zigbee
        - zone
        - zwave
        description: Haystack marker tags (non-conjunct marker defs of Haystack 4.0.0).
      contains:
        const: site
      description: 'The marker tags of the entity, verbatim Haystack tag names, as Haystack''s own RDF export encodes markers (ph:hasTag). Must contain ''site''. It carries the entity subtype markers (e.g. site), the options chosen for Haystack choices and any other marker such as his, cur, writable or hvac. Values expand to the Haystack def IRIs in JSON-LD. Documentation: https://project-haystack.org/doc/docHaystack/Rdf#instances'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#hasTag
    dis:
      type: string
      description: 'Display name for an entity. See the Haystack ''Ontology'' chapter chapter. Documentation: https://project-haystack.org/doc/lib-ph/dis'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#dis
    area:
      type: number
      description: 'Area of a shape or floor space. (Haystack Numbers carry their own unit; prefUnit ft², m². Smart Data Models fixes the SI unit.) Documentation: https://project-haystack.org/doc/lib-phIoT/area'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#area
        units: m²
    geoAddr:
      type: string
      description: 'Free form street address. Best practice is to follow local norms for a postal address. Typically this string includes the ''geoStreet'', ''geoCity'', ''geoState'' (in US), and ''geoPostalCode'': Examples: 1600 Pennsylvania Avenue NW, Washington, DC 20500 10 Downing St, Westminster, London SW1A 2AA, United Kingdom Champ de Mars, 5 Avenue Anatole France, 75007 Paris, France. Documentation: https://project-haystack.org/doc/lib-ph/geoAddr'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#geoAddr
    geoCity:
      type: string
      description: 'Geographic city or locality name. Documentation: https://project-haystack.org/doc/lib-ph/geoCity'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#geoCity
    geoCoord:
      type: object
      required:
      - lat
      - lng
      properties:
        lat:
          type: number
          minimum: -90
          maximum: 90
          description: Latitude in decimal degrees.
        lng:
          type: number
          minimum: -180
          maximum: 180
          description: Longitude in decimal degrees.
      description: 'Geographic coordinate as ''C(latitude,longitude)''. Encoded as in Haystack JSON (Hayson): an object with lat and lng. Documentation: https://project-haystack.org/doc/lib-ph/geoCoord'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#geoCoord
    geoCountry:
      type: string
      enum:
      - AF
      - AX
      - AL
      - DZ
      - AS
      - AD
      - AO
      - AI
      - AQ
      - AG
      - AR
      - AM
      - AW
      - AU
      - AT
      - AZ
      - BS
      - BH
      - BD
      - BB
      - BY
      - BE
      - BZ
      - BJ
      - BM
      - BT
      - BO
      - BO
      - BA
      - BA
      - BA
      - BW
      - BV
      - BR
      - IO
      - BN
      - BG
      - BF
      - BI
      - KH
      - CM
      - CA
      - CV
      - KY
      - CF
      - TD
      - CL
      - CN
      - CX
      - CC
      - CC
      - CO
      - KM
      - CG
      - CD
      - CK
      - CR
      - CI
      - HR
      - CU
      - CY
      - CZ
      - DK
      - DJ
      - DM
      - DO
      - EC
      - EG
      - SV
      - GQ
      - ER
      - EE
      - ET
      - FK
      - FK
      - FO
      - FJ
      - FI
      - FR
      - GF
      - PF
      - TF
      - GA
      - GM
      - GE
      - DE
      - GH
      - GI
      - GR
      - GL
      - GD
      - GP
      - GU
      - GT
      - GG
      - GN
      - GW
      - GY
      - HT
      - HM
      - VA
      - VA
      - HN
      - HK
      - HU
      - IS
      - IN
      - ID
      - IR
      - IR
      - IQ
      - IE
      - IM
      - IL
      - IT
      - JM
      - JP
      - JE
      - JO
      - KZ
      - KE
      - KI
      - KP
      - KR
      - KR
      - KW
      - KG
      - LA
      - LA
      - LV
      - LB
      - LS
      - LR
      - LY
      - LI
      - LT
      - LU
      - MO
      - MK
      - MK
      - MG
      - MW
      - MY
      - MV
      - ML
      - MT
      - MH
      - MQ
      - MR
      - MU
      - YT
      - MX
      - FM
      - FM
      - MD
      - MD
      - MC
      - MN
      - ME
      - MS
      - MA
      - MZ
      - MM
      - NA
      - NR
      - NP
      - NL
      - AN
      - NC
      - NZ
      - NI
      - NE
      - NG
      - NU
      - NF
      - MP
      - 'NO'
      - OM
      - PK
      - PW
      - PS
      - PS
      - PA
      - PG
      - PY
      - PE
      - PH
      - PN
      - PL
      - PT
      - PR
      - QA
      - RE
      - RO
      - RU
      - RW
      - BL
      - SH
      - SH
      - KN
      - LC
      - MF
      - PM
      - VC
      - WS
      - SM
      - ST
      - SA
      - SN
      - RS
      - SC
      - SL
      - SG
      - SK
      - SI
      - SB
      - SO
      - ZA
      - GS
      - ES
      - LK
      - SD
      - SR
      - SJ
      - SZ
      - SE
      - CH
      - SY
      - TW
      - TW
      - TJ
      - TZ
      - TZ
      - TH
      - TL
      - TG
      - TK
      - TO
      - TT
      - TN
      - TR
      - TM
      - TC
      - TV
      - UG
      - UA
      - AE
      - GB
      - GB
      - GB
      - GB
      - US
      - US
      - US
      - UM
      - UY
      - UZ
      - VU
      - EE
      - VE
      - VE
      - VN
      - VG
      - VI
      - WF
      - EH
      - YE
      - ZM
      - ZW
      description: 'Geographic country as ISO 3166-1 two letter code. Values: AF: Afghanistan; AX: Aland Islands; AL: Albania; DZ: Algeria; AS: American Samoa; AD: Andorra; AO: Angola; AI: Anguilla; AQ: Antarctica; AG: Antigua and Barbuda; AR: Argentina; AM: Armenia; AW: Aruba; AU: Australia; AT: Austria; AZ: Azerbaijan; BS: Bahamas; BH: Bahrain; BD: Bangladesh; BB: Barbados; BY: Belarus; BE: Belgium; BZ: Belize; BJ: Benin; BM: Bermuda; BT: Bhutan; BO: Bolivia, Plurinational State of; BO: Bolivia; BA: Bosnia and Herzegovina; BA: Bosnia; BA: Herzegovina; BW: Botswana; BV: Bouvet Island; BR: Brazil; IO: British Indian Ocean Territory; BN: Brunei Darussalam; BG: Bulgaria; BF: Burkina Faso; BI: Burundi; KH: Cambodia; CM: Cameroon; CA: Canada; CV: Cape Verde; KY: Cayman Islands; CF: Central African Republic; TD: Chad; CL: Chile; CN: China; CX: Christmas Island; CC: Cocos (keeling) Islands; CC: Cocos; CO: Colombia; KM: Comoros; CG: Congo; CD: Congo, the Democratic Republic of the; CK: Cook Islands; CR: Costa Rica; CI: Cote D''ivoire; HR: Croatia; CU: Cuba; CY: Cyprus; CZ: Czech Republic; DK: Denmark; DJ: Djibouti; DM: Dominica; DO: Dominican Republic; EC: Ecuador; EG: Egypt; SV: El Salvador; GQ: Equatorial Guinea; ER: Eritrea; EE: Estonia; ET: Ethiopia; FK: Falkland Islands (malvinas); FK: Falkland Islands; FO: Faroe Islands; FJ: Fiji; FI: Finland; FR: France; GF: French Guiana; PF: French Polynesia; TF: French Southern Territories; GA: Gabon; GM: Gambia; GE: Georgia; DE: Germany; GH: Ghana; GI: Gibraltar; GR: Greece; GL: Greenland; GD: Grenada; GP: Guadeloupe; GU: Guam; GT: Guatemala; GG: Guernsey; GN: Guinea; GW: Guinea-bissau; GY: Guyana; HT: Haiti; HM: Heard Island and Mcdonald Islands; VA: Holy See (vatican City State); VA: Vatican; HN: Honduras; HK: Hong Kong; HU: Hungary; IS: Iceland; IN: India; ID: Indonesia; IR: Iran, Islamic Republic of; IR: Iran; IQ: Iraq; IE: Ireland; IM: Isle of Man; IL: Israel; IT: Italy; JM: Jamaica; JP: Japan; JE: Jersey; JO: Jordan; KZ: Kazakhstan; KE: Kenya; KI: Kiribati; KP: Korea, Democratic People''s Republic of; KR: Korea, Republic of; KR: Korea; KW: Kuwait; KG: Kyrgyzstan; LA: Lao People''s Democratic Republic; LA: Lao; LV: Latvia; LB: Lebanon; LS: Lesotho; LR: Liberia; LY: Libyan Arab Jamahiriya; LI: Liechtenstein; LT: Lithuania; LU: Luxembourg; MO: Macao; MK: Macedonia, the Former Yugoslav Republic of; MK: Macedonia; MG: Madagascar; MW: Malawi; MY: Malaysia; MV: Maldives; ML: Mali; MT: Malta; MH: Marshall Islands; MQ: Martinique; MR: Mauritania; MU: Mauritius; YT: Mayotte; MX: Mexico; FM: Micronesia, Federated States of; FM: Micronesia; MD: Moldova, Republic of; MD: Moldova; MC: Monaco; MN: Mongolia; ME: Montenegro; MS: Montserrat; MA: Morocco; MZ: Mozambique; MM: Myanmar; NA: Namibia; NR: Nauru; NP: Nepal; NL: Netherlands; AN: Netherlands Antilles; NC: New Caledonia; NZ: New Zealand; NI: Nicaragua; NE: Niger; NG: Nigeria; NU: Niue; NF: Norfolk Island; MP: Northern Mariana Islands; NO: Norway; OM: Oman; PK: Pakistan; PW: Palau; PS: Palestinian Territory, Occupied; PS: Palestine; PA: Panama; PG: Papua New Guinea; PY: Paraguay; PE: Peru; PH: Philippines; PN: Pitcairn; PL: Poland; PT: Portugal; PR: Puerto Rico; QA: Qatar; RE: Reunion; RO: Romania; RU: Russian Federation; RW: Rwanda; BL: Saint Barthelemy; SH: Saint Helena, Ascension and Tristan Da Cunha; SH: Saint Helena; KN: Saint Kitts and Nevis; LC: Saint Lucia; MF: Saint Martin; PM: Saint Pierre and Miquelon; VC: Saint Vincent and the Grenadines; WS: Samoa; SM: San Marino; ST: Sao Tome and Principe; SA: Saudi Arabia; SN: Senegal; RS: Serbia; SC: Seychelles; SL: Sierra Leone; SG: Singapore; SK: Slovakia; SI: Slovenia; SB: Solomon Islands; SO: Somalia; ZA: South Africa; GS: South Georgia and the South Sandwich Islands; ES: Spain; LK: Sri Lanka; SD: Sudan; SR: Suriname; SJ: Svalbard and Jan Mayen; SZ: Swaziland; SE: Sweden; CH: Switzerland; SY: Syrian Arab Republic; TW: Taiwan, Province of China; TW: Taiwan; TJ: Tajikistan; TZ: Tanzania, United Republic of; TZ: Tanzania; TH: Thailand; TL: Timor-leste; TG: Togo; TK: Tokelau; TO: Tonga; TT: Trinidad
        and Tobago; TN: Tunisia; TR: Turkey; TM: Turkmenistan; TC: Turks and Caicos Islands; TV: Tuvalu; UG: Uganda; UA: Ukraine; AE: United Arab Emirates; GB: United Kingdom; GB: England; GB: Britain; GB: Great Britain; US: United States; US: United States of America; US: USA; UM: United States Minor Outlying Islands; UY: Uruguay; UZ: Uzbekistan; VU: Vanuatu; EE: Vatican City State See Holy; VE: Venezuela, Bolivarian Republic of; VE: Venezuela; VN: Viet Nam; VG: Virgin Islands, British; VI: Virgin Islands, U.S.; WF: Wallis and Futuna; EH: Western Sahara; YE: Yemen; ZM: Zambia; ZW: Zimbabwe. Documentation: https://project-haystack.org/doc/lib-ph/geoCountry'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#geoCountry
    geoCounty:
      type: string
      description: 'Geographic subdivision of US state. Documentation: https://project-haystack.org/doc/lib-ph/geoCounty'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#geoCounty
    geoElevation:
      type: number
      description: 'Elevation above sea-level of the location. Documentation: https://project-haystack.org/doc/lib-ph/geoElevation'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#geoElevation
        units: m
    geoPostalCode:
      type: string
      description: 'Geographic postal code; for US this is a five digit zip code. Documentation: https://project-haystack.org/doc/lib-ph/geoPostalCode'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#geoPostalCode
    geoState:
      type: string
      enum:
      - AL
      - AK
      - AS
      - AZ
      - AR
      - CA
      - CO
      - CT
      - DE
      - DC
      - FM
      - FL
      - GA
      - GU
      - HI
      - ID
      - IL
      - IN
      - IA
      - KS
      - KY
      - LA
      - ME
      - MH
      - MD
      - MA
      - MI
      - MN
      - MS
      - MO
      - MT
      - NE
      - NV
      - NH
      - NJ
      - NM
      - NY
      - NC
      - ND
      - MP
      - OH
      - OK
      - OR
      - PW
      - PA
      - PR
      - RI
      - SC
      - SD
      - TN
      - TX
      - UT
      - VA
      - VI
      - VT
      - WA
      - WV
      - WI
      - WY
      description: 'State or province name; for US this is two letter state code. May be used in other countries to model administrative area between the geoCity and geoCountry level. Values: AL: Alabama; AK: Alaska; AS: American Samoa; AZ: Arizona; AR: Arkansas; CA: California; CO: Colorado; CT: Connecticut; DE: Delaware; DC: District of Columbia; FM: Federated States of Micronesia; FL: Florida; GA: Georgia; GU: Guam; HI: Hawaii; ID: Idaho; IL: Illinois; IN: Indiana; IA: Iowa; KS: Kansas; KY: Kentucky; LA: Louisiana; ME: Maine; MH: Marshall Islands; MD: Maryland; MA: Massachusetts; MI: Michigan; MN: Minnesota; MS: Mississippi; MO: Missouri; MT: Montana; NE: Nebraska; NV: Nevada; NH: New Hampshire; NJ: New Jersey; NM: New Mexico; NY: New York; NC: North Carolina; ND: North Dakota; MP: Northern Mariana Islands; OH: Ohio; OK: Oklahoma; OR: Oregon; PW: Palau; PA: Pennsylvania; PR: Puerto Rico; RI: Rhode Island; SC: South Carolina; SD: South Dakota; TN: Tennessee; TX: Texas; UT: Utah; VA: Virginia; VI: Virgin Islands; VT: Vermont; WA: Washington; WV: West Virginia; WI: Wisconsin; WY: Wyoming. Documentation: https://project-haystack.org/doc/lib-ph/geoState'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#geoState
    geoStreet:
      type: string
      description: 'Geographic street address and name. Documentation: https://project-haystack.org/doc/lib-ph/geoStreet'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#geoStreet
    primaryFunction:
      type: string
      enum:
      - Adult Education
      - Ambulatory Surgical Center
      - Aquarium
      - Automobile Dealership
      - Bank Branch
      - Bar/Nightclub
      - Barracks
      - Bowling Alley
      - Casino
      - College/University
      - Convenience Store with Gas Station
      - Convenience Store without Gas Station
      - Convention Center
      - Courthouse
      - Data Center
      - Distribution Center
      - Drinking Water Treatment & Distribution
      - Enclosed Mall
      - Energy/Power Station
      - Fast Food Restaurant
      - Financial Office
      - Fire Station
      - Fitness Center/Health Club/Gym
      - Food Sales
      - Food Service
      - Hospital (General Medical & Surgical)
      - Hotel
      - Ice/Curling Rink
      - Indoor Arena
      - K-12 School
      - Laboratory
      - Library
      - Lifestyle Center
      - Mailing Center/Post Office
      - Manufacturing/Industrial Plant
      - Medical Office
      - Mixed Use Property
      - Movie Theater
      - Multifamily Housing
      - Museum
      - Non-Refrigerated Warehouse
      - Office
      - Other - Education
      - Other - Entertainment/Public Assembly
      - Other - Lodging/Residential
      - Other - Mall
      - Other - Public Services
      - Other - Recreation
      - Other - Restaurant/Bar
      - Other - Services
      - Other - Stadium
      - Other - Technology/Science
      - Other - Utility
      - Other
      - Other/Specialty Hospital
      - Outpatient Rehabilitation/Physical Therapy
      - Parking
      - Performing Arts
      - Personal Services (Health/Beauty, Dry Cleaning, etc)
      - Police Station
      - Pre-school/Daycare
      - Prison/Incarceration
      - Race Track
      - Refrigerated Warehouse
      - Repair Services (Vehicle, Shoe, Locksmith, etc)
      - Residence Hall/Dormitory
      - Restaurant
      - Retail Store
      - Roller Rink
      - Self-Storage Facility
      - Senior Care Community
      - Single Family Home
      - Social/Meeting Hall
      - Stadium (Closed)
      - Stadium (Open)
      - Strip Mall
      - Supermarket/Grocery Store
      - Swimming Pool
      - Transportation Terminal/Station
      - Urgent Care/Clinic/Other Outpatient
      - Veterinary Office
      - Vocational School
      - Wastewater Treatment Plant
      - Wholesale Club/Supercenter
      - Worship Facility
      - Zoo
      description: 'Primary function of building as US Energy Star key. Documentation: https://project-haystack.org/doc/lib-phIoT/primaryFunction'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#primaryFunction
    tz:
      type: string
      enum:
      - Abidjan
      - Adak
      - Adelaide
      - Algiers
      - Almaty
      - Amman
      - Anadyr
      - Anchorage
      - Andorra
      - Apia
      - Aqtau
      - Aqtobe
      - Araguaina
      - Ashgabat
      - Astrakhan
      - Asuncion
      - Athens
      - Atyrau
      - Auckland
      - Azores
      - Baghdad
      - Bahia
      - Bahia_Banderas
      - Baku
      - Bangkok
      - Barbados
      - Barnaul
      - Beirut
      - Belem
      - Belgrade
      - Belize
      - Berlin
      - Bermuda
      - Beulah
      - Bishkek
      - Bissau
      - Boa_Vista
      - Bogota
      - Boise
      - Bougainville
      - Brisbane
      - Broken_Hill
      - Brussels
      - Bucharest
      - Budapest
      - Buenos_Aires
      - Cairo
      - Cambridge_Bay
      - Campo_Grande
      - Canary
      - Cancun
      - Cape_Verde
      - Caracas
      - Casablanca
      - Casey
      - Catamarca
      - Cayenne
      - Center
      - Ceuta
      - Chagos
      - Chatham
      - Chicago
      - Chihuahua
      - Chisinau
      - Chita
      - Ciudad_Juarez
      - Colombo
      - Cordoba
      - Costa_Rica
      - Coyhaique
      - Cuiaba
      - Damascus
      - Danmarkshavn
      - Darwin
      - Davis
      - Dawson
      - Dawson_Creek
      - Denver
      - Detroit
      - Dhaka
      - Dili
      - Dubai
      - Dublin
      - Dushanbe
      - Easter
      - Edmonton
      - Efate
      - Eirunepe
      - El_Aaiun
      - El_Salvador
      - Eucla
      - Fakaofo
      - Famagusta
      - Faroe
      - Fiji
      - Fort_Nelson
      - Fortaleza
      - GMT
      - GMT+1
      - GMT+10
      - GMT+11
      - GMT+12
      - GMT+2
      - GMT+3
      - GMT+4
      - GMT+5
      - GMT+6
      - GMT+7
      - GMT+8
      - GMT+9
      - GMT-1
      - GMT-10
      - GMT-11
      - GMT-12
      - GMT-13
      - GMT-14
      - GMT-2
      - GMT-3
      - GMT-4
      - GMT-5
      - GMT-6
      - GMT-7
      - GMT-8
      - GMT-9
      - Galapagos
      - Gambier
      - Gaza
      - Gibraltar
      - Glace_Bay
      - Goose_Bay
      - Grand_Turk
      - Guadalcanal
      - Guam
      - Guatemala
      - Guayaquil
      - Guyana
      - Halifax
      - Havana
      - Hebron
      - Helsinki
      - Hermosillo
      - Ho_Chi_Minh
      - Hobart
      - Hong_Kong
      - Honolulu
      - Hovd
      - Indianapolis
      - Inuvik
      - Iqaluit
      - Irkutsk
      - Istanbul
      - Jakarta
      - Jamaica
      - Jayapura
      - Jerusalem
      - Johannesburg
      - Juba
      - Jujuy
      - Juneau
      - Kabul
      - Kaliningrad
      - Kamchatka
      - Kanton
      - Karachi
      - Kathmandu
      - Khandyga
      - Khartoum
      - Kiritimati
      - Kirov
      - Knox
      - Kolkata
      - Kosrae
      - Krasnoyarsk
      - Kuching
      - Kwajalein
      - Kyiv
      - La_Paz
      - La_Rioja
      - Lagos
      - Lima
      - Lindeman
      - Lisbon
      - London
      - Lord_Howe
      - Los_Angeles
      - Louisville
      - Macau
      - Maceio
      - Macquarie
      - Madeira
      - Madrid
      - Magadan
      - Makassar
      - Maldives
      - Malta
      - Managua
      - Manaus
      - Manila
      - Maputo
      - Marengo
      - Marquesas
      - Martinique
      - Matamoros
      - Mauritius
      - Mawson
      - Mazatlan
      - Melbourne
      - Mendoza
      - Menominee
      - Merida
      - Metlakatla
      - Mexico_City
      - Minsk
      - Miquelon
      - Moncton
      - Monrovia
      - Monterrey
      - Montevideo
      - Monticello
      - Moscow
      - Nairobi
      - Nauru
      - Ndjamena
      - New_Salem
      - New_York
      - Nicosia
      - Niue
      - Nome
      - Norfolk
      - Noronha
      - Noumea
      - Novokuznetsk
      - Novosibirsk
      - Nuuk
      - Ojinaga
      - Omsk
      - Oral
      - Pago_Pago
      - Palau
      - Palmer
      - Panama
      - Paramaribo
      - Paris
      - Perth
      - Petersburg
      - Phoenix
      - Pitcairn
      - Pontianak
      - Port-au-Prince
      - Port_Moresby
      - Porto_Velho
      - Prague
      - Puerto_Rico
      - Punta_Arenas
      - Pyongyang
      - Qatar
      - Qostanay
      - Qyzylorda
      - Rankin_Inlet
      - Rarotonga
      - Recife
      - Regina
      - Rel
      - Resolute
      - Riga
      - Rio_Branco
      - Rio_Gallegos
      - Riyadh
      - Rome
      - Rothera
      - Sakhalin
      - Salta
      - Samara
      - Samarkand
      - San_Juan
      - San_Luis
      - Santarem
      - Santiago
      - Santo_Domingo
      - Sao_Paulo
      - Sao_Tome
      - Saratov
      - Scoresbysund
      - Seoul
      - Shanghai
      - Simferopol
      - Singapore
      - Sitka
      - Sofia
      - South_Georgia
      - Srednekolymsk
      - St_Johns
      - Stanley
      - Swift_Current
      - Sydney
      - Tahiti
      - Taipei
      - Tallinn
      - Tarawa
      - Tashkent
      - Tbilisi
      - Tegucigalpa
      - Tehran
      - Tell_City
      - Thimphu
      - Thule
      - Tijuana
      - Tirane
      - Tokyo
      - Tomsk
      - Tongatapu
      - Toronto
      - Tripoli
      - Troll
      - Tucuman
      - Tunis
      - UTC
      - Ulaanbaatar
      - Ulyanovsk
      - Urumqi
      - Ushuaia
      - Ust-Nera
      - Vancouver
      - Vevay
      - Vienna
      - Vilnius
      - Vincennes
      - Vladivostok
      - Volgograd
      - Vostok
      - Warsaw
      - Whitehorse
      - Winamac
      - Windhoek
      - Winnipeg
      - Yakutat
      - Yakutsk
      - Yangon
      - Yekaterinburg
      - Yerevan
      - Zurich
      description: 'Timezone identifier from standard timezone database. Documentation: https://project-haystack.org/doc/lib-ph/tz'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#tz
    weatherStationRef:
      type: string
      format: uri
      description: 'Reference to weather station for to use this entity. Points to a WeatherStation entity. Documentation: https://project-haystack.org/doc/lib-phIoT/weatherStationRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#weatherStationRef
    yearBuilt:
      type: integer
      description: 'Original year of construction as four digit year such as 1980. Documentation: https://project-haystack.org/doc/lib-phIoT/yearBuilt'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#yearBuilt
    location:
      type: object
      required:
      - type
      - coordinates
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          maxItems: 3
          items:
            type: number
      description: 'Geojson reference to the item. Not a Haystack tag (Smart Data Models addition): GeoJSON Point [longitude, latitude] built from geoCoord, so that NGSI-LD geo-queries work.'
      x-ngsi:
        type: GeoProperty
  type: object
  description: Site is a geographic location of the built environment. Typically site maps to one building with its own unique street address. See the Haystack 'Sites' chapter chapter. (Project Haystack 4.0.0 entity 'site', Xeto spec ph::Site. Tag names verbatim; marker tags in hasTag.)
  required:
  - id
  - type
  - hasTag
  x-version: 0.0.1
  x-model-tags: ProjectHaystack,Haystack4,SmartBuildings,BuildingAutomation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Site/schema.json
  x-license-url: https://spdx.org/licenses/AFL-3.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Site NGSI-v2 key-values Example

Here is an example of a Site in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Site:bravo-b-0000",
  "type": "Site",
  "hasTag": [
    "site"
  ],
  "area": 7246.4,
  "dis": "Bravo",
  "geoAddr": "123 Some Rd, Fort Wayne, IN 46900",
  "geoCity": "Fort Wayne",
  "geoCountry": "US",
  "geoCounty": "US",
  "geoPostalCode": "46900",
  "geoState": "IN",
  "geoStreet": "123 Some Rd",
  "primaryFunction": "Hospital (General Medical & Surgical)",
  "tz": "Chicago",
  "weatherStationRef": "urn:ngsi-ld:WeatherStation:bravo-b-042f",
  "yearBuilt": 2000,
  "source": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-0000), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out; area converted from 78000 ft² to m²."
}
```

</details>

#### Site NGSI-v2 normalized Example

Here is an example of a Site in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Site:bravo-b-0000",
  "type": "Site",
  "hasTag": {
    "type": "StructuredValue",
    "value": [
      "site"
    ]
  },
  "area": {
    "type": "Number",
    "value": 7246.4
  },
  "dis": {
    "type": "Text",
    "value": "Bravo"
  },
  "geoAddr": {
    "type": "Text",
    "value": "123 Some Rd, Fort Wayne, IN 46900"
  },
  "geoCity": {
    "type": "Text",
    "value": "Fort Wayne"
  },
  "geoCountry": {
    "type": "Text",
    "value": "US"
  },
  "geoCounty": {
    "type": "Text",
    "value": "US"
  },
  "geoPostalCode": {
    "type": "Text",
    "value": "46900"
  },
  "geoState": {
    "type": "Text",
    "value": "IN"
  },
  "geoStreet": {
    "type": "Text",
    "value": "123 Some Rd"
  },
  "primaryFunction": {
    "type": "Text",
    "value": "Hospital (General Medical & Surgical)"
  },
  "tz": {
    "type": "Text",
    "value": "Chicago"
  },
  "weatherStationRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:WeatherStation:bravo-b-042f"
  },
  "yearBuilt": {
    "type": "Number",
    "value": 2000
  },
  "source": {
    "type": "Text",
    "value": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-0000), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out; area converted from 78000 ft² to m²."
  }
}
```

</details>

#### Site NGSI-LD key-values Example

Here is an example of a Site in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Site:bravo-b-0000",
  "type": "Site",
  "hasTag": [
    "site"
  ],
  "area": 7246.4,
  "dis": "Bravo",
  "geoAddr": "123 Some Rd, Fort Wayne, IN 46900",
  "geoCity": "Fort Wayne",
  "geoCountry": "US",
  "geoCounty": "US",
  "geoPostalCode": "46900",
  "geoState": "IN",
  "geoStreet": "123 Some Rd",
  "primaryFunction": "Hospital (General Medical & Surgical)",
  "tz": "Chicago",
  "weatherStationRef": "urn:ngsi-ld:WeatherStation:bravo-b-042f",
  "yearBuilt": 2000,
  "source": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-0000), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out; area converted from 78000 ft² to m².",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Site/context.jsonld"
  ]
}
```

</details>

#### Site NGSI-LD normalized Example

Here is an example of a Site in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Site:bravo-b-0000",
  "type": "Site",
  "hasTag": {
    "type": "Property",
    "value": [
      "site"
    ]
  },
  "area": {
    "type": "Property",
    "value": 7246.4
  },
  "dis": {
    "type": "Property",
    "value": "Bravo"
  },
  "geoAddr": {
    "type": "Property",
    "value": "123 Some Rd, Fort Wayne, IN 46900"
  },
  "geoCity": {
    "type": "Property",
    "value": "Fort Wayne"
  },
  "geoCountry": {
    "type": "Property",
    "value": "US"
  },
  "geoCounty": {
    "type": "Property",
    "value": "US"
  },
  "geoPostalCode": {
    "type": "Property",
    "value": "46900"
  },
  "geoState": {
    "type": "Property",
    "value": "IN"
  },
  "geoStreet": {
    "type": "Property",
    "value": "123 Some Rd"
  },
  "primaryFunction": {
    "type": "Property",
    "value": "Hospital (General Medical & Surgical)"
  },
  "tz": {
    "type": "Property",
    "value": "Chicago"
  },
  "weatherStationRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:WeatherStation:bravo-b-042f"
  },
  "yearBuilt": {
    "type": "Property",
    "value": 2000
  },
  "source": {
    "type": "Property",
    "value": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-0000), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out; area converted from 78000 ft² to m²."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Site/context.jsonld"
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
