<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AccidentInvolvedPerson
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/madrid-accidentes-trafico)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A record of one person involved in a traffic accident in the City of Madrid, as registered by the Policia Municipal (drivers, passengers, pedestrians, witnesses). The source dataset publishes one row per involved person, not per accident -- accident-level fields (location, weather, type, coordinates) are repeated identically across every person in the same accident, which this candidate's entity design mirrors faithfully. Source: 'Accidentes de Trafico de la Ciudad de Madrid', Direccion General de la Policia Municipal, version November 2023.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AccidentInvolvedPerson'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `numExpediente[string]`: Case file number, format AAAASNNNNNN where AAAA is the accident year and S denotes a case with an accident (num_expediente in the source). Shared by every person involved in the same accident -- use this to group rows into a single accident if needed.
- `fecha[date]`: Date of the accident (fecha in the source). Source format is dd/mm/aaaa; converted to ISO 8601 (YYYY-MM-DD) here.
- `hora[string]`: Time of the accident (hora in the source), as recorded verbatim -- H:MM:SS, not zero-padded. NOTE: the source PDF specification states hour values are bucketed into 1-hour ranges, but the real published CSV data has full minute-level precision; this candidate follows the real data.
- `localizacion[string]`: Location description: 'calle 1 - calle 2' for an intersection, or a single street (localizacion in the source).
- `numero[string]`: Street number, when meaningful for the location (numero in the source). Kept as a string since it is sometimes absent for intersections.
- `codDistrito[string]`: District code, 1-21 (cod_distrito in the source).
- `distrito[string]`: District name (distrito in the source).
- `tipoAccidente[string]`: Type of accident (tipo_accidente in the source). NOTE: the source PDF describes 8 broad categories in prose (e.g. grouping frontal/fronto-lateral/lateral collisions under one 'Colision doble' heading), but the real published data records 13 more granular values; this candidate enumerates the values actually observed in the real data.
- `estadoMeteorologico[string]`: Weather conditions at the time of the accident (estado_meteorologico in the source; the source CSV header itself carries an accent -- 'meteorológico' -- not present in the source PDF specification). Includes the literal value 'NULL' and the inconsistently-capitalised 'LLuvia intensa', preserved exactly as they appear in the real published data.
- `tipoVehiculo[string]`: Type of vehicle involved (tipo_vehiculo in the source). Enumerates all 35 distinct values observed in the real published data, including the literal value 'NULL' (used e.g. for pedestrians, who are not associated with a vehicle).
- `tipoPersona[string]`: Role of the person in the accident (tipo_persona in the source): driver, passenger or pedestrian.
- `rangoEdad[string]`: Age bracket of the affected person (rango_edad in the source).
- `sexo[string]`: Sex of the affected person (sexo in the source). NOTE: the source PDF specification states the possible values are 'hombre, Mujer o no asignado', but the real published data uses 'Desconocido' rather than 'no asignado'; this candidate follows the real data.
- `codLesividad[string]`: Injury severity code (cod_lesividad in the source; see the source PDF for the full code table). Kept as a string enum rather than a number because the real published data uses the literal value 'NULL' for the majority of rows (no assessed injury), which the source PDF describes as occurring on a blank line instead -- this candidate follows the real data.
- `lesividad[string]`: Injury severity description, corresponding to codLesividad (lesividad in the source).
- `coordenadaXUtm[number]`: X coordinate of the accident location, in the ETRS89 / UTM zone 30N projected coordinate system (coordenada_x_utm in the source; not WGS84 -- no verified reprojection was available at translation time, see standard-metadata.yaml).
- `coordenadaYUtm[number]`: Y coordinate of the accident location, in the ETRS89 / UTM zone 30N projected coordinate system (Coordenada_y_utm in the source, capitalised inconsistently there).
- `positivaAlcohol[string]`: Whether the person tested positive for alcohol (positiva_alcohol in the source). Includes the literal value 'NULL' observed in the real data, in addition to the 'N'/'S' values described in the source PDF.
- `positivaDroga[string]`: Whether the person tested positive for drugs (positiva_droga in the source): the literal string 'NULL', or '1' if positive.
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
AccidentInvolvedPerson:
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
      - AccidentInvolvedPerson
      description: NGSI-LD Entity type. It must be equal to 'AccidentInvolvedPerson'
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
    numExpediente:
      type: string
      description: Case file number, format AAAASNNNNNN where AAAA is the accident year and S denotes a case with an accident (num_expediente in the source). Shared by every person involved in the same accident -- use this to group rows into a single accident if needed.
      x-ngsi:
        type: Property
      pattern: ^[0-9]{4}S[0-9]{6}$
    fecha:
      type: string
      description: Date of the accident (fecha in the source). Source format is dd/mm/aaaa; converted to ISO 8601 (YYYY-MM-DD) here.
      x-ngsi:
        type: Property
      format: date
    hora:
      type: string
      description: 'Time of the accident (hora in the source), as recorded verbatim -- H:MM:SS, not zero-padded. NOTE: the source PDF specification states hour values are bucketed into 1-hour ranges, but the real published CSV data has full minute-level precision; this candidate follows the real data.'
      x-ngsi:
        type: Property
    localizacion:
      type: string
      description: 'Location description: ''calle 1 - calle 2'' for an intersection, or a single street (localizacion in the source).'
      x-ngsi:
        type: Property
    numero:
      type: string
      description: Street number, when meaningful for the location (numero in the source). Kept as a string since it is sometimes absent for intersections.
      x-ngsi:
        type: Property
    codDistrito:
      type: string
      description: District code, 1-21 (cod_distrito in the source).
      x-ngsi:
        type: Property
    distrito:
      type: string
      description: District name (distrito in the source).
      x-ngsi:
        type: Property
    tipoAccidente:
      type: string
      enum:
      - Alcance
      - Atropello a animal
      - Atropello a persona
      - Caída
      - Choque contra obstáculo fijo
      - Colisión frontal
      - Colisión fronto-lateral
      - Colisión lateral
      - Colisión múltiple
      - Despeñamiento
      - Otro
      - Solo salida de la vía
      - Vuelco
      description: 'Type of accident (tipo_accidente in the source). NOTE: the source PDF describes 8 broad categories in prose (e.g. grouping frontal/fronto-lateral/lateral collisions under one ''Colision doble'' heading), but the real published data records 13 more granular values; this candidate enumerates the values actually observed in the real data.'
      x-ngsi:
        type: Property
    estadoMeteorologico:
      type: string
      enum:
      - Despejado
      - Granizando
      - LLuvia intensa
      - Lluvia débil
      - 'NULL'
      - Nublado
      - Se desconoce
      description: Weather conditions at the time of the accident (estado_meteorologico in the source; the source CSV header itself carries an accent -- 'meteorológico' -- not present in the source PDF specification). Includes the literal value 'NULL' and the inconsistently-capitalised 'LLuvia intensa', preserved exactly as they appear in the real published data.
      x-ngsi:
        type: Property
    tipoVehiculo:
      type: string
      enum:
      - Ambulancia SAMUR
      - Autobus EMT
      - Autobús
      - Autobús articulado
      - Autobús articulado EMT
      - Autocaravana
      - Bicicleta
      - Bicicleta EPAC (pedaleo asistido)
      - Camión de bomberos
      - Camión rígido
      - Ciclo
      - Ciclo de motor L1e-A
      - Ciclomotor
      - Ciclomotor de dos ruedas L1e-B
      - Cuadriciclo ligero
      - Cuadriciclo no ligero
      - Furgoneta
      - Maquinaria de obras
      - Microbús <= 17 plazas
      - Moto de tres ruedas > 125cc
      - Motocicleta > 125cc
      - Motocicleta hasta 125cc
      - 'NULL'
      - Otros vehículos con motor
      - Otros vehículos sin motor
      - Patinete no eléctrico
      - Remolque
      - Semiremolque
      - Sin especificar
      - Todo terreno
      - Tractocamión
      - Tren/metro
      - Turismo
      - VMU eléctrico
      - Vehículo articulado
      description: Type of vehicle involved (tipo_vehiculo in the source). Enumerates all 35 distinct values observed in the real published data, including the literal value 'NULL' (used e.g. for pedestrians, who are not associated with a vehicle).
      x-ngsi:
        type: Property
    tipoPersona:
      type: string
      enum:
      - Conductor
      - Pasajero
      - Peatón
      description: 'Role of the person in the accident (tipo_persona in the source): driver, passenger or pedestrian.'
      x-ngsi:
        type: Property
    rangoEdad:
      type: string
      enum:
      - De 10 a 14 años
      - De 15 a 17 años
      - De 18 a 20 años
      - De 21 a 24 años
      - De 25 a 29 años
      - De 30 a 34 años
      - De 35 a 39 años
      - De 40 a 44 años
      - De 45 a 49 años
      - De 50 a 54 años
      - De 55 a 59 años
      - De 6 a 9 años
      - De 60 a 64 años
      - De 65 a 69 años
      - De 70 a 74 años
      - Desconocido
      - Menor de 5 años
      - Más de 74 años
      description: Age bracket of the affected person (rango_edad in the source).
      x-ngsi:
        type: Property
    sexo:
      type: string
      enum:
      - Desconocido
      - Hombre
      - Mujer
      description: 'Sex of the affected person (sexo in the source). NOTE: the source PDF specification states the possible values are ''hombre, Mujer o no asignado'', but the real published data uses ''Desconocido'' rather than ''no asignado''; this candidate follows the real data.'
      x-ngsi:
        type: Property
    codLesividad:
      type: string
      enum:
      - '1'
      - '14'
      - '2'
      - '3'
      - '4'
      - '5'
      - '6'
      - '7'
      - '77'
      - 'NULL'
      description: Injury severity code (cod_lesividad in the source; see the source PDF for the full code table). Kept as a string enum rather than a number because the real published data uses the literal value 'NULL' for the majority of rows (no assessed injury), which the source PDF describes as occurring on a blank line instead -- this candidate follows the real data.
      x-ngsi:
        type: Property
    lesividad:
      type: string
      enum:
      - Asistencia sanitaria ambulatoria con posterioridad
      - Asistencia sanitaria inmediata en centro de salud o mutua
      - Asistencia sanitaria sólo en el lugar del accidente
      - Atención en urgencias sin posterior ingreso
      - Fallecido 24 horas
      - Ingreso inferior o igual a 24 horas
      - Ingreso superior a 24 horas
      - 'NULL'
      - Se desconoce
      - Sin asistencia sanitaria
      description: Injury severity description, corresponding to codLesividad (lesividad in the source).
      x-ngsi:
        type: Property
    coordenadaXUtm:
      type: number
      description: X coordinate of the accident location, in the ETRS89 / UTM zone 30N projected coordinate system (coordenada_x_utm in the source; not WGS84 -- no verified reprojection was available at translation time, see standard-metadata.yaml).
      x-ngsi:
        type: Property
    coordenadaYUtm:
      type: number
      description: Y coordinate of the accident location, in the ETRS89 / UTM zone 30N projected coordinate system (Coordenada_y_utm in the source, capitalised inconsistently there).
      x-ngsi:
        type: Property
    positivaAlcohol:
      type: string
      enum:
      - N
      - 'NULL'
      - S
      description: Whether the person tested positive for alcohol (positiva_alcohol in the source). Includes the literal value 'NULL' observed in the real data, in addition to the 'N'/'S' values described in the source PDF.
      x-ngsi:
        type: Property
    positivaDroga:
      type: string
      enum:
      - '1'
      - 'NULL'
      description: 'Whether the person tested positive for drugs (positiva_droga in the source): the literal string ''NULL'', or ''1'' if positive.'
      x-ngsi:
        type: Property
  type: object
  description: 'A record of one person involved in a traffic accident in the City of Madrid, as registered by the Policia Municipal (drivers, passengers, pedestrians, witnesses). The source dataset publishes one row per involved person, not per accident -- accident-level fields (location, weather, type, coordinates) are repeated identically across every person in the same accident, which this candidate''s entity design mirrors faithfully. Source: ''Accidentes de Trafico de la Ciudad de Madrid'', Direccion General de la Policia Municipal, version November 2023.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: Madrid,TrafficAccident,OpenData
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/madrid-accidentes-trafico/models/AccidentInvolvedPerson/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/madrid-accidentes-trafico
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### AccidentInvolvedPerson NGSI-v2 key-values Example

Here is an example of a AccidentInvolvedPerson in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccidentInvolvedPerson:2023S000001-1",
  "type": "AccidentInvolvedPerson",
  "numExpediente": "2023S000001",
  "fecha": "2023-01-01",
  "hora": "1:15:00",
  "localizacion": "AVDA. ALFONSO XIII, 33",
  "numero": "33",
  "codDistrito": "5",
  "distrito": "CHAMARTÍN",
  "tipoAccidente": "Alcance",
  "estadoMeteorologico": "Despejado",
  "tipoVehiculo": "Todo terreno",
  "tipoPersona": "Conductor",
  "rangoEdad": "De 55 a 59 años",
  "sexo": "Mujer",
  "codLesividad": "14",
  "lesividad": "Sin asistencia sanitaria",
  "coordenadaXUtm": 443397.0,
  "coordenadaYUtm": 4478129.0,
  "positivaAlcohol": "N",
  "positivaDroga": "NULL"
}
```

</details>

#### AccidentInvolvedPerson NGSI-v2 normalized Example

Here is an example of a AccidentInvolvedPerson in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccidentInvolvedPerson:2023S000001-1",
  "type": "AccidentInvolvedPerson",
  "numExpediente": {
    "type": "Text",
    "value": "2023S000001"
  },
  "fecha": {
    "type": "DateTime",
    "value": "2023-01-01"
  },
  "hora": {
    "type": "Text",
    "value": "1:15:00"
  },
  "localizacion": {
    "type": "Text",
    "value": "AVDA. ALFONSO XIII, 33"
  },
  "numero": {
    "type": "Text",
    "value": "33"
  },
  "codDistrito": {
    "type": "Text",
    "value": "5"
  },
  "distrito": {
    "type": "Text",
    "value": "CHAMARTÍN"
  },
  "tipoAccidente": {
    "type": "Text",
    "value": "Alcance"
  },
  "estadoMeteorologico": {
    "type": "Text",
    "value": "Despejado"
  },
  "tipoVehiculo": {
    "type": "Text",
    "value": "Todo terreno"
  },
  "tipoPersona": {
    "type": "Text",
    "value": "Conductor"
  },
  "rangoEdad": {
    "type": "Text",
    "value": "De 55 a 59 años"
  },
  "sexo": {
    "type": "Text",
    "value": "Mujer"
  },
  "codLesividad": {
    "type": "Text",
    "value": "14"
  },
  "lesividad": {
    "type": "Text",
    "value": "Sin asistencia sanitaria"
  },
  "coordenadaXUtm": {
    "type": "Number",
    "value": 443397.0
  },
  "coordenadaYUtm": {
    "type": "Number",
    "value": 4478129.0
  },
  "positivaAlcohol": {
    "type": "Text",
    "value": "N"
  },
  "positivaDroga": {
    "type": "Text",
    "value": "NULL"
  }
}
```

</details>

#### AccidentInvolvedPerson NGSI-LD key-values Example

Here is an example of a AccidentInvolvedPerson in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccidentInvolvedPerson:2023S000001-1",
  "type": "AccidentInvolvedPerson",
  "numExpediente": "2023S000001",
  "fecha": "2023-01-01",
  "hora": "1:15:00",
  "localizacion": "AVDA. ALFONSO XIII, 33",
  "numero": "33",
  "codDistrito": "5",
  "distrito": "CHAMARTÍN",
  "tipoAccidente": "Alcance",
  "estadoMeteorologico": "Despejado",
  "tipoVehiculo": "Todo terreno",
  "tipoPersona": "Conductor",
  "rangoEdad": "De 55 a 59 años",
  "sexo": "Mujer",
  "codLesividad": "14",
  "lesividad": "Sin asistencia sanitaria",
  "coordenadaXUtm": 443397.0,
  "coordenadaYUtm": 4478129.0,
  "positivaAlcohol": "N",
  "positivaDroga": "NULL",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/madrid-accidentes-trafico/models/AccidentInvolvedPerson/context.jsonld"
  ]
}
```

</details>

#### AccidentInvolvedPerson NGSI-LD normalized Example

Here is an example of a AccidentInvolvedPerson in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccidentInvolvedPerson:2023S000001-1",
  "type": "AccidentInvolvedPerson",
  "numExpediente": {
    "type": "Property",
    "value": "2023S000001"
  },
  "fecha": {
    "type": "Property",
    "value": "2023-01-01"
  },
  "hora": {
    "type": "Property",
    "value": "1:15:00"
  },
  "localizacion": {
    "type": "Property",
    "value": "AVDA. ALFONSO XIII, 33"
  },
  "numero": {
    "type": "Property",
    "value": "33"
  },
  "codDistrito": {
    "type": "Property",
    "value": "5"
  },
  "distrito": {
    "type": "Property",
    "value": "CHAMARTÍN"
  },
  "tipoAccidente": {
    "type": "Property",
    "value": "Alcance"
  },
  "estadoMeteorologico": {
    "type": "Property",
    "value": "Despejado"
  },
  "tipoVehiculo": {
    "type": "Property",
    "value": "Todo terreno"
  },
  "tipoPersona": {
    "type": "Property",
    "value": "Conductor"
  },
  "rangoEdad": {
    "type": "Property",
    "value": "De 55 a 59 años"
  },
  "sexo": {
    "type": "Property",
    "value": "Mujer"
  },
  "codLesividad": {
    "type": "Property",
    "value": "14"
  },
  "lesividad": {
    "type": "Property",
    "value": "Sin asistencia sanitaria"
  },
  "coordenadaXUtm": {
    "type": "Property",
    "value": 443397.0
  },
  "coordenadaYUtm": {
    "type": "Property",
    "value": 4478129.0
  },
  "positivaAlcohol": {
    "type": "Property",
    "value": "N"
  },
  "positivaDroga": {
    "type": "Property",
    "value": "NULL"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/madrid-accidentes-trafico/models/AccidentInvolvedPerson/context.jsonld"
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
