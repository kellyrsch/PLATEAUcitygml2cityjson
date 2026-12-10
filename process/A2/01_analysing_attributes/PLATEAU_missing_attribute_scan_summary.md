# PLATEAU missing-attribute scan — results

Method: HTTP Range reads of the ZIP central directory + class-scoped scan of `uro:` tags in `udx/bldg/*.gml` (no full-city downloads). All 298 latest CityGML datasets (excluding the 6 already analysed) were sampled; ~78 attribute-richest / LOD4 / largest cities were fully text-scanned.

## Attributes not found anywhere (8)

| row | parent | attribute |
|----:|--------|-----------|
| 24 | uro:BuildingDetailAttribute | `uro:majorUsage2` |
| 28 | uro:BuildingDetailAttribute | `uro:detailedUsage2` |
| 29 | uro:BuildingDetailAttribute | `uro:detailedUsage3` |
| 41 | uro:BuildingDetailAttribute | `uro:standardFloorAreaRate` |
| 43 | uro:BuildingDetailAttribute | `uro:eaveHeight` |
| 56 | uro:LargeCustomerFacilityAttribute | `uro:availability` |
| 62 | uro:LargeCustomerFacilityAttribute | `uro:note` |
| 87 | uro:DataQualityAttribute | `uro:tranDataAcquisition` |

These are defined as optional (minOccurs=0) in the i-UR `urbanObject.xsd`, but no latest PLATEAU building file populates them. `tranDataAcquisition` is a i-UR 4.0-era addition; it was absent from both bldg and tran files.

## Recommended covering set (11 cities → 35/43 attributes)

Total CityGML download ≈ **12.5 GB**.

| city | code | year | size | attributes covered |
|------|------|-----:|-----:|--------------------|
| 福島市 | 07201 | 2025 | 1070 MB | `implementingBody`, `vacancy`, `publicSurveyDataQualityAttribute` |
| 横浜市 | 14100 | 2024 | 2777 MB | `branchID`, `partID`, `publicSurveyDataQualityAttribute`, `srcScaleLod3`, `srcScaleLod4`, `publicSurveySrcDescLod3`, `publicSurveySrcDescLod4` |
| 川崎市 | 14130 | 2022 | 1851 MB | `groundFloorUsage`, `secondFloorUsage`, `thirdFloorUsage`, `basementUsage`, `publicSurveyDataQualityAttribute` |
| 大阪市 | 27100 | 2025 | 1580 MB | `branchID`, `partID`, `groundFloorUsage`, `secondFloorUsage`, `thirdFloorUsage`, `basementFirstUsage`, `basementSecondUsage`, `publicSurveyDataQualityAttribute`, `srcScaleLod3`, `publicSurveySrcDescLod3` |
| 久留米市 | 40203 | 2020 | 1682 MB | `name`, `capacity`, `owner`, `keyTenants`, `reference`, `publicSurveyDataQualityAttribute` |
| 三郷町 | 29343 | 2025 | 117 MB | `appearanceSrcDescLod0`, `appearanceSrcDescLod1`, `publicSurveyDataQualityAttribute` |
| いの町 | 39386 | 2024 | 642 MB | `developmentArea`, `name`, `totalFloorArea`, `totalStoreFloorArea`, `yearOpened`, `publicSurveyDataQualityAttribute` |
| 相馬市 | 07209 | 2023 | 384 MB | `serialNumberOfBuildingCertification`, `buildingCoverageRate`, `floorAreaRate`, `class`, `name`, `yearOpened`, `yearClosed`, `publicSurveyDataQualityAttribute` |
| うきは市 | 40225 | 2025 | 834 MB | `vacancy`, `buildingCoverageRate`, `floorAreaRate`, `note`, `class`, `name`, `totalFloorArea`, `inauguralDate`, `publicSurveyDataQualityAttribute`, `srcScaleLod3`, `publicSurveySrcDescLod3` |
| 海田町 | 34304 | 2025 | 210 MB | `branchID`, `reference`, `publicSurveyDataQualityAttribute` |
| むつ市 | 02208 | 2022 | 1349 MB | `majorUsage`, `class`, `name`, `totalFloorArea`, `publicSurveyDataQualityAttribute` |

## Attribute → city in the set

| attribute | parent | city |
|-----------|--------|------|
| `uro:branchID` | uro:BuildingIDAttribute | 横浜市, 大阪市, 海田町 |
| `uro:partID` | uro:BuildingIDAttribute | 横浜市, 大阪市 |
| `uro:serialNumberOfBuildingCertification` | uro:BuildingDetailAttribute | 相馬市 |
| `uro:developmentArea` | uro:BuildingDetailAttribute | いの町 |
| `uro:implementingBody` | uro:BuildingDetailAttribute | 福島市 |
| `uro:reference` | uro:BuildingDetailAttribute | 海田町 |
| `uro:majorUsage` | uro:BuildingDetailAttribute | むつ市 |
| `uro:groundFloorUsage` | uro:BuildingDetailAttribute | 川崎市, 大阪市 |
| `uro:secondFloorUsage` | uro:BuildingDetailAttribute | 川崎市, 大阪市 |
| `uro:thirdFloorUsage` | uro:BuildingDetailAttribute | 川崎市, 大阪市 |
| `uro:basementUsage` | uro:BuildingDetailAttribute | 川崎市 |
| `uro:basementFirstUsage` | uro:BuildingDetailAttribute | 大阪市 |
| `uro:basementSecondUsage` | uro:BuildingDetailAttribute | 大阪市 |
| `uro:vacancy` | uro:BuildingDetailAttribute | 福島市, うきは市 |
| `uro:buildingCoverageRate` | uro:BuildingDetailAttribute | 相馬市, うきは市 |
| `uro:floorAreaRate` | uro:BuildingDetailAttribute | 相馬市, うきは市 |
| `uro:note` | uro:BuildingDetailAttribute | うきは市 |
| `uro:class` | uro:LargeCustomerFacilityAttribute | 相馬市, うきは市, むつ市 |
| `uro:name` | uro:LargeCustomerFacilityAttribute | 久留米市, いの町, 相馬市, うきは市, むつ市 |
| `uro:capacity` | uro:LargeCustomerFacilityAttribute | 久留米市 |
| `uro:owner` | uro:LargeCustomerFacilityAttribute | 久留米市 |
| `uro:totalFloorArea` | uro:LargeCustomerFacilityAttribute | いの町, うきは市, むつ市 |
| `uro:totalStoreFloorArea` | uro:LargeCustomerFacilityAttribute | いの町 |
| `uro:inauguralDate` | uro:LargeCustomerFacilityAttribute | うきは市 |
| `uro:yearOpened` | uro:LargeCustomerFacilityAttribute | いの町, 相馬市 |
| `uro:yearClosed` | uro:LargeCustomerFacilityAttribute | 相馬市 |
| `uro:keyTenants` | uro:LargeCustomerFacilityAttribute | 久留米市 |
| `uro:reference` | uro:LargeCustomerFacilityAttribute | 久留米市 |
| `uro:appearanceSrcDescLod0` | uro:DataQualityAttribute | 三郷町 |
| `uro:appearanceSrcDescLod1` | uro:DataQualityAttribute | 三郷町 |
| `uro:publicSurveyDataQualityAttribute` | uro:DataQualityAttribute | 福島市, 横浜市, 川崎市, 大阪市, 久留米市, 三郷町, いの町, 相馬市, うきは市, 海田町, むつ市 |
| `uro:srcScaleLod3` | uro:PublicSurveyDataQualityAttribute | 横浜市, 大阪市, うきは市 |
| `uro:srcScaleLod4` | uro:PublicSurveyDataQualityAttribute | 横浜市 |
| `uro:publicSurveySrcDescLod3` | uro:PublicSurveyDataQualityAttribute | 横浜市, 大阪市, うきは市 |
| `uro:publicSurveySrcDescLod4` | uro:PublicSurveyDataQualityAttribute | 横浜市 |

Notes:

- 5 cities are mandatory because they are the only source of at least one attribute: 福島市 (implementingBody), 横浜市 (srcScaleLod4, publicSurveySrcDescLod4), 川崎市 (basementUsage), 大阪市 (basementFirst/SecondUsage), 久留米市 (capacity, keyTenants).

- Smaller subsets still cover most attributes; the 5 mandatory cities alone cover 20/43.

- Detection is schema/element presence, matching the `bldgWithAttrCount` logic of `plateau_ade_analysis_v3.py` (class-scoped, so duplicate leaf names such as `totalFloorArea` under different classes are separated).
