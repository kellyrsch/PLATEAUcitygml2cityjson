# PLATEAU i-UR `uro` schema versions (2.0–4.0): comparison and compatibility

Analysis date: 2026-12-18

Prompts: 
> Hi, this is a website with PLATEAU i-UR ADE uro schemas: https://www.geospatial.jp/iur/schemas/uro/. Can you compare the different versions (2.0, 3.0, 3.1, 3.2, 4.0) and give the differences/updates and how backward compatible they are? As in, if I make a CityJSON Extension with YAML config file and a general YAML LinkML schema file of e.g. uro version 3.2, is that also usable/compatible with uro version 3.1 or 2.0, or can it only be applied to the version it was made for? 

> Can you write this summary to a markdown file "uro_versions_comparison.md" in /home/kellyrsch/mscthesis/ together with a more detailed description of the differences between versions 3.2 and 3.1 and what should be added (which spelling aliases, missing additions etc.) to make a 3.2 based LinkML schema and CityJSON Extension etc. compatible with version 3.1 as well. For this extra part, only include bldg attributes 

Sources:

- i-UR `uro` XML Schemas: `https://www.geospatial.jp/iur/schemas/uro/<version>/urbanObject.xsd`
- i-UR code lists: `https://www.geospatial.jp/iur/codelists/<version>/`
- i-UR specification PDFs: `https://www.geospatial.jp/iur/shiyouan<version with underscore>.pdf`

The version labels on the server are different namespaces/generations of the Urban Planning ADE (i-UR) for CityGML. They are not patch-compatible schema revisions. The 4.0 PDF is explicitly marked **Draft** (dated 2026-03-19), and it states that 3.2 and 4.0 are compatible “in principle”, not at the XML-schema level.

## 1. Summary

A LinkML schema or CityJSON Extension generated for **uro 3.2**:

- is fully usable for **3.2**;
- is mostly usable for **3.1** for the common building (`bldg`) subset after adding a small number of compatibility aliases/accommodations (see Section 5);
- is **not** directly usable for **3.0** or **2.0** because those versions have renamed or structurally different attributes (especially data-quality, disaster-risk and key-value attributes);
- is only **semantically** related to **4.0**: 4.0 moves to CityGML 3.0/GML 3.2, a new namespace and `urc` module, a different ADE mechanism, PascalCase ADE elements, and consolidated/removed classes.

In practice, treat LinkML schemas and CityJSON Extensions as **versioned artifacts**. Use one extension/schema per i-UR edition, or a canonical model with per-edition mappings/conversion. A 3.1/3.2 compatibility layer is reasonable; 2.0 and 4.0 need separate modules or converters.

## 2. Schema inventory

Counts below are from the published `urbanObject.xsd` files and the `.xml` files in the corresponding codelist directories. `simpleTypes` counts are the schema's `xs:simpleType` definitions; codelist counts are directory files, which also include codelists used by other i-UR modules.

| Version | XSD `version` | CityGML / GML | `uro` namespace | Top-level `element`s | `complexType`s | `simpleType`s | Codelist `.xml` files | Spec PDF |
|---|---:|---|---|---:|---:|---:|---:|---|
| 2.0 | 2.0 | CityGML 2.0 / GML 3.1.1 | `https://www.geospatial.jp/iur/uro/2.0` | 49 | 54 | 3 | 134 | ver.2.0, covers 2022-04-28 (PDF shows March 23/April 28, 2022) |
| 3.0 | 3.0.4 | CityGML 2.0 / GML 3.1.1 | `https://www.geospatial.jp/iur/uro/3.0` | 267 | 345 | 9 | 336 | ver.3.0, PDF dated 2023-11-20 |
| 3.1 | 3.1.2 | CityGML 2.0 / GML 3.1.1 | `https://www.geospatial.jp/iur/uro/3.1` | 268 | 335 | 7 | 271 | ver.3.1, 2024-03-22 |
| 3.2 | 3.2.1 | CityGML 2.0 / GML 3.1.1 | `https://www.geospatial.jp/iur/uro/3.2` | 273 | 341 | 8 | 278 | ver.3.2, 2025-03-21 |
| 4.0 | 4.0.2 | CityGML 3.0 / GML 3.2 | `https://geospatial.jp/iur/uro/4.0` (plus `https://geospatial.jp/iur/urc/4.0`) | 137 | 273 | 6 | 315 | Version 4.0, Draft, 2026-03-19 |

Notes:

- 2.0–3.2 use the `https://www.geospatial.jp/...` namespace host; 4.0 drops `www` and uses `https://geospatial.jp/...`.
- 4.0 introduces a separate `urc` module (`i-UR Core`) for attributes that were previously in `uro`.
- The `uro` module is one of several i-UR modules; `urf`, `urg`, `urt` also exist across versions, while `urc` is new in 4.0.

## 3. Version-by-version changes

### 2.0 → 3.0

- Expands from a small core to a comprehensive urban model. Top-level elements: 49 → 267 (2 removed, 220 added). Complex types: 54 → 345 (2 removed, 293 added, 6 changed).
- New domains include tunnels, bridges, construction/underground objects, port/harbour facilities, railways, IFC/BIM attributes, indoor attributes, digital-mapping (`Dm…`) attributes, facility attributes, risk attributes, use-case attributes, etc.
- Only two top-level elements are removed:
  - `RoadDataQualityAttribute`
  - `roadDataQualityAttribute` (the property element)
- 2.0 `RoadDataQualityAttribute` / `roadDataQualityAttribute` correspond to the 3.0 `TransportationDataQualityAttribute` / `tranDataQualityAttribute` family.
- Six existing complex types change, mostly additively:
  - `BuildingDataQualityAttributeType`: `lodType` maxOccurs 2 → 3
  - `CityFurnitureDataQualityAttributeType`: `lodType` maxOccurs unbounded → 1
  - `CityFurnitureDetailAttributeType`: `facilityType` `xs:string` → `gml:CodeType`
  - `LandUseDetailAttributeType`: adds optional `id`
  - `LargeCustomerFacilityAttributeType`: adds optional `yearOpened`, `yearClosed`
  - `TrafficVolumeAttributeType`: adds optional `routeName`, `averageInboundTravelSpeedNotCongestion`, `averageOutboundTravelSpeedNotCongestion`
- The `CityFurnitureDataQualityAttributeType` multiplicity change is restrictive; the rest are additive or string-compatible (`gml:CodeType` accepts string content).
- Compatibility: **largely backward-compatible for the 2.0 data subset**, apart from the namespace change, the road-quality rename, and the strict `lodType` limit.

### 3.0 → 3.1

This is the most disruptive small-version change for data-quality and risk attributes.

- Top-level elements: 267 → 268 (29 removed, 30 added).
- Complex types: 345 → 335 (34 removed, 24 added, 12 changed).
- Codelist files: 336 → 271 (78 removed, 13 added).
- Data-quality classes were consolidated into common `DataQualityAttribute` and `PublicSurveyDataQualityAttribute`:
  - `buildingDataQualityAttribute` → `bldgDataQualityAttribute`
  - `cityFurnitureDataQualityAttribute` → `frnDataQualityAttribute`
  - `BuildingDataQualityAttributeType`, `CityFurnitureDataQualityAttributeType`, `LandUseDataQualityAttributeType`, `TransportationDataQualityAttributeType`, etc. → `DataQualityAttributeType`
  - `BuildingDataQualityAttribute` and other per-domain data-quality wrapper classes are removed.
- Data-quality fields were rewritten per LoD:
  - 3.0-style fields such as `srcScale`, `geometrySrcDesc`, `appearanceSrcDesc`, `thematicSrcDesc`, `lod1HeightType`, `lodType`
  - 3.1-style fields: `geometrySrcDescLod0..4`, `appearanceSrcDescLod0..4`, `lodType`, `lod1HeightType`, plus nested `publicSurveyDataQualityAttribute` containing `srcScaleLod0..4` and `publicSurveySrcDescLod0..4`
- Disaster-risk and key-value classes were consolidated/renamed:
  - `buildingDisasterRiskAttribute` → `bldgDisasterRiskAttribute`
  - `WaterBodyFloodingRiskAttribute`, `WaterBodyHighTideRiskAttribute`, etc. → shared `FloodingRiskAttribute` subtypes
  - `keyValuePairAttribute` → per-domain `bldgKeyValuePairAttribute`, `bridKeyValuePairAttribute`, `luseKeyValuePairAttribute`, `tranKeyValuePairAttribute`, `tunKeyValuePairAttribute`, `vegKeyValuePairAttribute`, `wtrKeyValuePairAttribute`, `demKeyValuePairAttribute`, `frnKeyValuePairAttribute`, etc.
- New classes include `BuildingUsecaseAttribute`, `TrafficObjectUsecaseAttribute`, `ParkFacilityLongevityPlanAttribute`, `ParkHealthAssessment`, `LongevityMeasures`, `NumberOfFacilities`, `CountermeasuresCost`, `RepairsBeforeParkHealthAssessment`, and `ReservoirFloodingRiskAttribute`.
- Typo fixes include:
  - `innerDiamiter` → `innerDiameter`
  - `outerDiamiter` → `outerDiameter`
  - `lefEndDistance` → `leftEndDistance`
  - `mesureType` → `measureType`
  - `numberofOccupants` → `numberOfOccupants`
  - `perfix` → `prefix`
  - `referenceSource` → `referencedSource`
  - `indoorFutnitureAttribute` → `indoorFurnitureAttribute`
  - `IndoorTacatileTileAttribute` → `IndoorTactileTileAttribute`
- `KeyValuePairAttributeType` gains `codeValue`; `ManholeType` gains `elevation`; `SewerPipeType` gains `invertElevationUpstream`, `invertElevationDownstream`, `flowDirection`.
- Compatibility: **not backward-compatible**. 3.0 and 3.1 data cannot validate against each other's schemas without renaming and restructuring fields.

### 3.1 → 3.2

This change is essentially additive, with a small number of typo/type fixes.

- Top-level elements: 268 → 273 (0 removed, 5 added).
- Complex types: 335 → 341 (0 removed, 6 added, 7 changed).
- Codelist files: 271 → 278 (2 removed, 9 added).
- Added point-cloud support:
  - elements: `AbstractPointCloud`, `PointCloud`, `PointCloudSpecAttribute`, `pointCloud`
  - complex types: `AbstractPointCloudPropertyType`, `AbstractPointCloudType`, `PointCloudPropertyType`, `PointCloudSpecAttributePropertyType`, `PointCloudSpecAttributeType`, `PointCloudType`
- Added a top-level element declaration `IfcCoordinateReferenceSystemSelect`; the complex type `IfcCoordinateReferenceSystemSelectType` already existed in 3.1.
- Seven changed complex types:
  - `ConstructionBaseAttributeType`: `administorator` → `administrator`
  - `HeightType`: `status` type `HeightStatusValue` → `HightStatusValue`
  - `IfcSpaceType`: `interiorOrExteriorSpace` type `IfcInternalOrExternalEnum` → `ifcInternalOrExternalEnum`
  - `IndoorTactileTileAttributeType`: `roof` type `xs:string` → `gml:CodeType`
  - `PortEnvironmentalImprovementFacilityType`: `totalFoorArea` → `totalFloorArea`
  - `RealEstateIDAttributeType`: no longer extends `BuildingAttributeType`; the global element `RealEstateIDAttribute` no longer substitutes `BuildingAttribute`
  - `TransitionCurveTypeType`: `intersection` type `LengthType` → `MeasureType`
- Codelist removals:
  - `LengthAttribute_mesureType.xml`
  - `PublicSurveyDataQualityAttribute_publicSurveySrcDesc.xml`
- Codelist additions:
  - `CyberportMarinaAndPBS_areaType.xml`
  - `PointCloudSpecAttribute_class.xml`
  - `PointCloudSpecAttribute_function.xml`
  - `PointCloudSpecAttribute_pointCloudAssociationMethod.xml`
  - `PointCloudSpecAttribute_pointSubsamplingInfo.xml`
  - `PointCloudSpecAttribute_spectralBandSet.xml`
  - `PointCloudSpecAttribute_srcFilteringCriteria.xml`
  - `PointCloudSpecAttribute_srcScale.xml`
  - `PointCloud_mimeType.xml`
- Compatibility: **highly backward-compatible** for the common subset because nothing was removed, but 3.1 data using one of the old spellings/types will not validate against a strict 3.2 schema, and 3.2 data using a new spelling/type will not validate against 3.1.

### 3.2 → 4.0

4.0 is a new generation for CityGML 3.0.

- Top-level elements: 273 → 137 (139 removed, 3 added).
- Complex types: 341 → 273 (74 removed, 6 added).
- Codelist files: 278 → 315 (4 removed, 41 added).
- CityGML 2.0 → CityGML 3.0; GML 3.1.1 → GML 3.2.
- Namespace changes:
  - `https://www.geospatial.jp/iur/uro/3.2` → `https://geospatial.jp/iur/uro/4.0`
  - new `https://geospatial.jp/iur/urc/4.0` module for common ADE content
- ADE encoding mechanism changes:
  - 3.2: abstract URO feature/object types plus lowercase property elements (for example `uro:buildingDetailAttribute`)
  - 4.0: CityGML 3.0 ADE hooks (`bldg:ADEOfAbstractBuilding`, `core:ADEOfAbstractCityObject`, etc.) and PascalCase ADE elements (`uro:BuildingDetailAttribute`)
- The 4.0 foreword says:

  > Urban Planning ADE version 3.2 and version 4.0 are compatible in principle. However, classes and properties that have been removed from Urban Planning ADE are no longer needed due to their addition to CityGML 3.0. Furthermore, redundant classes and attributes have been consolidated. As a result, there is compatibility between CityGML 2.0 combined with Urban Planning ADE version 3.2 and CityGML 3.0 combined with Urban Planning ADE version 4.0.

- The 4.0 PDF is a **Draft** (2026-03-19) and says verification is planned for FY2026 and FY2027.
- Common attributes are moved to `urc` (for example `DataQualityAttribute`, `DisasterRiskAttribute`, `DmAttribute`, `KeyValuePairAttribute`, `PublicSurveyDataQualityAttribute`).
- Classes that are now native CityGML 3.0 concepts (boundary surfaces, construction, point cloud, etc.) are removed or consolidated.
- 4.0 adds:
  - `OtherConstructionInstallation`
  - `OtherConstructiveElement`
  - `CityFurnitureExtendedGeometry`
- Other data changes include:
  - 23 `xs:gYear` fields and 1 `xs:gYearMonth` field become `xs:date`
  - `StringOrRefType` → `xs:string` in `MaintenanceHistoryAttributeType.description`
  - two address properties become untyped/defined in another way (`IfcBuildingType.buildingAddress`, `IfcSiteType.siteAddress`)
  - 36 complex types change their base to a CityGML 3.0 ADE base type
  - 18 association property types add `gml:OwnershipAttributeGroup` in addition to `gml:AssociationAttributeGroup`
  - 7 indoor attribute types add a required `source` element
  - `ConstructionStructureAttributeType` adds `otherConstructionInstallation` and `otherConstructiveElement`
  - removals include `PublicLandType.area` and `RailwayTrackAttributeType.directionType`
- Compatibility: **semantic compatibility by mapping/conversion**, not XML-schema compatibility. Namespaces, element names, ADE placement, GML version and data types all differ.

## 4. Compatibility matrix and use with CityJSON / LinkML

Assuming a LinkML schema and CityJSON Extension built for the **3.2 `uro` schema**, including the exact 3.2 names and structures:

| Used with data/schema version | Verdict | What is needed |
|---|---|---|
| 3.2 | Full | None for the modeled subset |
| 3.1 | High / partial | Legacy alias for `totalFoorArea`; do not enforce 3.1 `RealEstateIDAttribute` inheritance/substitution; handle codelist differences and any 3.1 values; missing 3.2-only additions (PointCloud, etc.) are harmless if optional |
| 3.0 | Low–medium | Major data-quality, risk and key-value names/structures differ; add 3.0 mapping/legacy classes or convert data |
| 2.0 | Low | 2.0 is a much smaller model with different data-quality classes and `roadDataQualityAttribute`; use a separate 2.0 module or conversion |
| 4.0 | Semantic only | New namespace/module, CityGML 3.0 ADE mechanism, PascalCase elements, `urc` common attributes, date/type changes; requires a converter |

### 4.1 CityJSON Extension notes

- A CityJSON Extension is a JSON Schema document (`*.ext.json`). If you use a YAML config as the source, keep that config versioned as well; the output extension should carry the i-UR version explicitly in its `name`, `version`, description, or metadata convention.
- `versionCityJSON` only specifies the CityJSON version (for example `2.0`); it does **not** identify the i-UR edition.
- CityJSON Extensions do not have XML namespaces; extension attribute and CityObject names are plain JSON strings. Encode the i-UR edition in the extension name/version and/or use a naming convention for your attribute keys.
- For a single extension used with multiple i-UR versions, either:
  - include a superset of attribute keys and accept version-specific legacy names, or
  - generate/version separate extension profiles per i-UR edition and choose the profile from the source version.
- If the extension validates 3.1 building data as well, the compatibility items in Section 5 must be present in the extension schema (not just in LinkML).

### 4.2 LinkML notes

- LinkML classes/slots/enums are names; there is no automatic i-UR version negotiation.
- LinkML imports require unique element names; importing a 3.1 and 3.2 generated schema into one LinkML schema will collide. Use separate modules, renamed classes, or a canonical model with mappings.
- `aliases` are metadata; to actually validate a legacy spelling such as `totalFoorArea`, declare an explicit legacy slot/attribute (possibly `deprecated`) or preprocess the data.
- Recommended options:
  1. Separate LinkML module per i-UR edition, sharing common definitions.
  2. A canonical LinkML model (stable semantic slots) plus per-edition schema/mapping and a conversion step.
  3. For 3.1/3.2 only: one 3.2 module plus a small compatibility profile as listed in Section 5.

## 5. Detailed 3.2 vs 3.1 comparison: building (`bldg`) attributes only

This section intentionally excludes IFC (`ifc*`) and indoor (`indoor*`) attributes and their nested types. It covers the remaining `uro` attributes attachable to `bldg` objects.

### 5.1 Scope and comparison method

The scope is the 12 top-level `uro` property elements whose `substitutionGroup` targets `bldg:*` and whose names are not `ifc*` or `indoor*`, plus all complex types reachable from them through property types and substitution groups (for example `FacilityAttribute` and its `PortAttribute` subtypes, `DisasterRiskAttribute`, `DmAttribute`, `DataQualityAttribute`, `KeyValuePairAttribute`, `BuildingDetailAttribute`, `BuildingIDAttribute`, `RealEstateIDAttribute`, `LargeCustomerFacilityAttribute`, etc.).

The 12 roots are identical in 3.1 and 3.2:

| `uro` property element | Property type (same in 3.1 and 3.2) | Substitution group (same in 3.1 and 3.2) |
|---|---|---|
| `bldgDataQualityAttribute` | `uro:DataQualityAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `bldgDisasterRiskAttribute` | `uro:DisasterRiskAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `bldgDmAttribute` | `uro:DmAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `bldgFacilityAttribute` | `uro:FacilityAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `bldgFacilityIdAttribute` | `uro:FacilityIdAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `bldgFacilityTypeAttribute` | `uro:FacilityTypeAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `bldgKeyValuePairAttribute` | `uro:KeyValuePairAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `bldgRealEstateIDAttribute` | `uro:RealEstateIDAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `bldgUsecaseAttribute` | `uro:BuildingUsecaseAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `buildingDetailAttribute` | `uro:BuildingDetailAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `buildingIDAttribute` | `uro:BuildingIDAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |
| `largeCustomerFacilityAttribute` | `uro:LargeCustomerFacilityAttributePropertyType` | `bldg:_GenericApplicationPropertyOfAbstractBuilding` |

Excluded from this section: `UndergroundBuilding` (a feature type rather than an attribute root), the seven `ifc*` attribute roots (`ifcBoundarySurfaceAttribute`, `ifcBuildingAttribute`, `ifcBuildingFurnitureAttribute`, `ifcBuildingInstallationAttribute`, `ifcIntBuildingInstallationAttribute`, `ifcOpeningAttribute`, `ifcRoomAttribute`) and the six `indoor*` roots (`indoorBoundarySurfaceAttribute`, `indoorBuildingAttribute`, `indoorFurnitureAttribute`, `indoorIntInstallationAttribute`, `indoorOpeningAttribute`, `indoorRoomAttribute`), together with their nested types.

Within the defined scope, comparing the 3.1 and 3.2 XSDs gives:

- top-level bldg attribute roots added/removed: **none**;
- reachable URO complex types: **69 in both**, with no type additions or removals;
- changed reachable complex types: **2**.

### 5.2 Changed type 1: `PortEnvironmentalImprovementFacilityType`

Reachability from a building attribute:

`bldgFacilityAttribute` → `uro:FacilityAttributePropertyType` → `uro:FacilityAttribute` → `uro:PortAttribute` → `uro:PortEnvironmentalImprovementFacility` → `uro:PortEnvironmentalImprovementFacilityType`

| Item | 3.1 | 3.2 |
|---|---|---|
| Field name | `totalFoorArea` | `totalFloorArea` |
| Occurrence | `minOccurs=0`, `maxOccurs=1` | `minOccurs=0`, `maxOccurs=1` |
| Type | `gml:MeasureType` | `gml:MeasureType` |

Effect: 3.1 data containing `<uro:totalFoorArea>` is not valid against the 3.2 schema because the element name no longer exists; 3.2 data containing `<uro:totalFloorArea>` is not valid against 3.1. All other fields of this type are unchanged.

### 5.3 Changed type 2: `RealEstateIDAttributeType`

Reachability from a building attribute:

`bldgRealEstateIDAttribute` → `uro:RealEstateIDAttributePropertyType` → `uro:RealEstateIDAttribute` → `uro:RealEstateIDAttributeType`

| Item | 3.1 | 3.2 |
|---|---|---|
| Complex-type base | extends `uro:BuildingAttributeType` | no base class (standalone complex type) |
| `uro:RealEstateIDAttribute` global element | `substitutionGroup="uro:BuildingAttribute"` | no substitution group |
| Fields | `realEstateIDOfBuilding`, `numberOfBuildingUnitOwnership`, `realEstateIDOfBuildingUnitOwnership`, `numberOfRealEstateIDOfLand`, `realEstateIDOfLand`, `matchingScore` | identical field names, order, occurrence and types |

Field multiplicities:

- `realEstateIDOfBuilding`: 1..1, `xs:string`
- `numberOfBuildingUnitOwnership`: 0..1, `xs:integer`
- `realEstateIDOfBuildingUnitOwnership`: 0..unbounded, `xs:string`
- `numberOfRealEstateIDOfLand`: 0..1, `xs:integer`
- `realEstateIDOfLand`: 0..unbounded, `xs:string`
- `matchingScore`: 1..1, `xs:integer`

Effect: the instance fields are unchanged, so the bldg property `bldgRealEstateIDAttribute` remains usable in both versions. The difference is in the class hierarchy/substitution mechanism: 3.2 no longer makes `RealEstateIDAttribute` a `BuildingAttribute`. A strict model that requires the inheritance/substitution relationship to hold for 3.1 data would be wrong for 3.2, and a model that assumes it for 3.2 would reject 3.1.

### 5.4 Codelist differences relevant to bldg attributes

Between 3.1 and 3.2, among the 269 shared codelist files only `Common_localPublicAuthorities.xml` and `Common_sex.xml` changed content. The relevant details for bldg attributes are:

- `PublicSurveyDataQualityAttribute_publicSurveySrcDesc.xml` exists in 3.1 and is **absent in 3.2**.
  - It corresponds to `publicSurveySrcDescLod0..4` in `PublicSurveyDataQualityAttributeType`, reachable through `bldgDataQualityAttribute` → `DataQualityAttributeType.publicSurveyDataQualityAttribute`.
  - The XSD fields themselves are identical in 3.1 and 3.2 (`gml:CodeType`, optional, unbounded).
  - Any codelist/enum binding used for 3.1 must therefore be kept separately or those fields must remain permissive (`CodeType`/string) when validating 3.1 data.
- `CyberportMarinaAndPBS_areaType.xml` is added in 3.2.
  - It applies to the existing `areaType` field in `CyberportMarinaAndPBSType`, reachable through `bldgFacilityAttribute` → `FacilityAttribute` → `PortAttribute` → `CyberportMarinaAndPBS`.
  - 3.2 defines code `0` = 防波堤内 and `1` = 防波堤外.
  - `areaType` exists in both 3.1 and 3.2; if a strict enum is used, accept the 3.1 values as well (or keep the field string/`CodeType`-permissive).
- `Common_localPublicAuthorities.xml` changed additively (added Hamamatsu ward entries `22138` and `22139`). No existing codes were removed; relevant to administrative-code values such as prefecture/city codes in `bldgFacilityIdAttribute` if your schema uses this codelist.
- Other codelist changes are not reachable from bldg attributes: `LengthAttribute_mesureType.xml` removed, PointCloud/PointCloudSpecAttribute codelists added, and the `Common_sex.xml` internal name capitalization fix.

### 5.5 What to add for 3.1 compatibility with a 3.2-based LinkML schema

No 3.1 bldg attribute roots, fields or types are missing from 3.2 except the legacy spelling `totalFoorArea` and the different inheritance/substitution relationship of `RealEstateIDAttribute`. The following additions/accommodations are sufficient for the scoped bldg attributes:

1. **`totalFoorArea` legacy field**
   - Add an optional field/slot `totalFoorArea` alongside `totalFloorArea` on the port environmental improvement facility class, with the same range (`MeasureType`/measure).
   - Mark it as deprecated/legacy, for example with a note such as `i-UR 3.1 spelling of totalFloorArea`.
   - Do not emit both by default. If your pipeline must enforce one-of, add a constraint or normalize before validation. In LinkML, remember that `aliases` alone does not create a validating slot; declare the legacy slot explicitly or preprocess 3.1 data by renaming `totalFoorArea` to `totalFloorArea`.

2. **`RealEstateIDAttribute` inheritance/substitution**
   - Keep the field class with exactly the six fields listed in Section 5.3.
   - Do not require `is_a: BuildingAttributeType` (or an equivalent base) for a class that must accept both 3.1 and 3.2 data. For 3.1, `BuildingAttributeType` has an empty sequence, so no data fields are lost by ignoring the base.
   - Do not encode the `substitutionGroup` condition into data validation. Keep `bldgRealEstateIDAttribute` as a bldg property in both profiles.

3. **Codelist/enum compatibility**
   - For `publicSurveySrcDescLod0..4`, keep the 3.1 codelist as a legacy enum or use a permissive string/`CodeType` range; do not force a 3.2-only codelist (3.2 has no corresponding `publicSurveySrcDesc` file).
   - For `CyberportMarinaAndPBS.areaType`, accept values `0` and `1` (and legacy 3.1 values if your 3.1 data uses others); if a strict enum is used, use a union/fallback or normalize.
   - `Common_localPublicAuthorities` can be used as-is; 3.2 is a superset for that codelist.

4. **Keep the complete 12-root inventory**
   - Ensure the LinkML model still exposes all 12 root attributes listed in Section 5.1. No root attribute should be removed or renamed when adding the compatibility layer.
   - 3.2-only additions such as PointCloud are outside bldg attributes and need no 3.1 compatibility logic for this subset.

### 5.6 What to add/check in a 3.2-based CityJSON Extension

The 12 bldg attribute roots and their names are identical in 3.1 and 3.2. In the CityJSON Extension:

1. **Include all 12 bldg attribute keys** in `extraAttributes` for the CityObject type(s) where your mapping attaches URO building attributes (for example `Building`, and `BuildingPart` if your mapping applies `bldg:AbstractBuilding` attributes there).
2. **Allow the legacy `totalFoorArea` key** wherever the port environmental improvement facility fields are represented (especially if you flatten nested URO attribute objects). Either:
   - declare `totalFoorArea` as an optional legacy attribute/property next to `totalFloorArea`, or
   - convert 3.1 input to `totalFloorArea` before validation.
3. **Keep `bldgRealEstateIDAttribute`** unchanged; no inheritance/substitution check is needed in JSON. Confirm the extension accepts the same six fields.
4. **Codelists in JSON values**:
   - `publicSurveySrcDescLod0..4` are plain string values; do not restrict them to a 3.2-only enum, or include the 3.1 codelist values.
   - `areaType` should accept `0` and `1`; be permissive for any 3.1-era values.
5. **Version metadata**: record the source i-UR edition (3.1 or 3.2) in the extension metadata/version. Do not rely on `versionCityJSON` for that; if one extension file serves both editions, document the compatibility aliases and the canonical 3.2 output.

### 5.7 Minimal compatibility checklist (bldg only)

- [ ] All 12 bldg property roots are present in the 3.2 LinkML/CityJSON model.
- [ ] `totalFoorArea` is accepted for 3.1 data, mapped to/aliased with `totalFloorArea`.
- [ ] `RealEstateIDAttribute` does not require `BuildingAttributeType` inheritance or `BuildingAttribute` substitution to validate.
- [ ] `publicSurveySrcDescLod0..4` accepts 3.1 codelist values or is unconstrained.
- [ ] `CyberportMarinaAndPBS.areaType` accepts the 3.2 values `0`/`1` and legacy 3.1 values.
- [ ] No IFC or indoor attribute compatibility changes are included in this bldg-only profile.

## 6. Source and reproducibility notes

- The counts and differences above were derived directly from the published XSDs by comparing top-level `xs:element` names, `xs:complexType` definitions (bases, element sequences, attributes), and codelist files.
- For the bldg-only 3.1/3.2 section, the closure included concrete substitution-group members of the abstract property heads used by bldg attributes (`FacilityAttribute`, `DisasterRiskAttribute`, `DmAttribute`, `DataQualityAttribute` targets, etc.), while excluding `IfcAttribute` and `IndoorAttribute` branches.
- XSD URLs:
  - `https://www.geospatial.jp/iur/schemas/uro/2.0/urbanObject.xsd`
  - `https://www.geospatial.jp/iur/schemas/uro/3.0/urbanObject.xsd`
  - `https://www.geospatial.jp/iur/schemas/uro/3.1/urbanObject.xsd`
  - `https://www.geospatial.jp/iur/schemas/uro/3.2/urbanObject.xsd`
  - `https://www.geospatial.jp/iur/schemas/uro/4.0/urbanObject.xsd`
- `urc` 4.0 schema: `https://www.geospatial.jp/iur/schemas/urc/4.0/urbanCore.xsd`
- Specification PDFs:
  - `https://www.geospatial.jp/iur/shiyouan2_0.pdf`
  - `https://www.geospatial.jp/iur/shiyouan3_0.pdf`
  - `https://www.geospatial.jp/iur/shiyouan3_1.pdf`
  - `https://www.geospatial.jp/iur/shiyouan3_2.pdf`
  - `https://www.geospatial.jp/iur/shiyouan4_0.pdf` (Draft)
