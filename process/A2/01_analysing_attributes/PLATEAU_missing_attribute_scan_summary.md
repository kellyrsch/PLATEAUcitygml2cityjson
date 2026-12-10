# PLATEAU missing-attribute scan — results

Prompt:
> Hi, I have analysed the urban object module attributes in the latest CityGML datasets from the cities/areas: Takeshiba, Hachioji, Sapporo, Matsumoto, Matsuyama, and Fukuoka. For the analysis I used the python script ‘plateau_ade_analysis_v3.py’. I found that throughout these six cities, several attributes are not represented/present at all. In the first sheet called “Analysis and Selection” in the file "C:\Users\Kelly\Documents\Geomatics\MSc_Thesis\A2_Midterm\01_analysing_attributes\PLATEAU ADE Attribute Analysis.xlsx" you can find which attributes I’m talking about. The attribute names are in column D, with the parent attribute in column C. If there is no percentage in one of the columns L-W, the attribute was absent from all analysed datasets (it says “-“ instead of a percentage or other value in all the cells in the row of the attribute). Can you first make a list of all attributes that were not present in the analysed datasets?

> Now, on this website you can find PLATEAU data to download per city/area: https://www.mlit.go.jp/plateau/open-data/. An example of a specific page to download the latext CityGML data is this one (Sapporo): https://www.geospatial.jp/ckan/dataset/plateau-01100-sapporo-shi-2020/resource/4c7dcef2-b946-40e2-bd16-e8327a7f1082. Is there a way for you to quickly scan different cities and tell which attributes are (likely) included in the CityGML data? If so, I want to perform a quick scan of cities that are not included in the current attribute analysis yet, that (are likely to) contain the absent attributes as we just established from the Excel. I would want to know one or a few cities that contain complimentary attributes so that I can download the data from that city/those cities to include in my analysis so that all attributes are represented at least once. 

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
| 福島市 (Fukushima) | 07201 | 2025 | 1070 MB | `implementingBody`, `vacancy`, `publicSurveyDataQualityAttribute` |
| 横浜市 (Yokohama) | 14100 | 2024 | 2777 MB | `branchID`, `partID`, `publicSurveyDataQualityAttribute`, `srcScaleLod3`, `srcScaleLod4`, `publicSurveySrcDescLod3`, `publicSurveySrcDescLod4` |
| 川崎市 (Kawasaki) | 14130 | 2022 | 1851 MB | `groundFloorUsage`, `secondFloorUsage`, `thirdFloorUsage`, `basementUsage`, `publicSurveyDataQualityAttribute` |
| 大阪市 (Osaka) | 27100 | 2025 | 1580 MB | `branchID`, `partID`, `groundFloorUsage`, `secondFloorUsage`, `thirdFloorUsage`, `basementFirstUsage`, `basementSecondUsage`, `publicSurveyDataQualityAttribute`, `srcScaleLod3`, `publicSurveySrcDescLod3` |
| 久留米市 (Kurume) | 40203 | 2020 | 1682 MB | `name`, `capacity`, `owner`, `keyTenants`, `reference`, `publicSurveyDataQualityAttribute` |
| 三郷町 (Sango) | 29343 | 2025 | 117 MB | `appearanceSrcDescLod0`, `appearanceSrcDescLod1`, `publicSurveyDataQualityAttribute` |
| いの町 (Ino) | 39386 | 2024 | 642 MB | `developmentArea`, `name`, `totalFloorArea`, `totalStoreFloorArea`, `yearOpened`, `publicSurveyDataQualityAttribute` |
| 相馬市 (Soma) | 07209 | 2023 | 384 MB | `serialNumberOfBuildingCertification`, `buildingCoverageRate`, `floorAreaRate`, `class`, `name`, `yearOpened`, `yearClosed`, `publicSurveyDataQualityAttribute` |
| うきは市 (Ukiha) | 40225 | 2025 | 834 MB | `vacancy`, `buildingCoverageRate`, `floorAreaRate`, `note`, `class`, `name`, `totalFloorArea`, `inauguralDate`, `publicSurveyDataQualityAttribute`, `srcScaleLod3`, `publicSurveySrcDescLod3` |
| 海田町 (Kaita) | 34304 | 2025 | 210 MB | `branchID`, `reference`, `publicSurveyDataQualityAttribute` |
| むつ市 (Mutsu) | 02208 | 2022 | 1349 MB | `majorUsage`, `class`, `name`, `totalFloorArea`, `publicSurveyDataQualityAttribute` |

## Attribute → city in the set

| attribute | parent | city |
|-----------|--------|------|
| `uro:branchID` | uro:BuildingIDAttribute | 横浜市 (Yokohama), 大阪市 (Osaka), 海田町 (Kaita) |
| `uro:partID` | uro:BuildingIDAttribute | 横浜市 (Yokohama), 大阪市 (Osaka) |
| `uro:serialNumberOfBuildingCertification` | uro:BuildingDetailAttribute | 相馬市 (Soma) |
| `uro:developmentArea` | uro:BuildingDetailAttribute | いの町 (Ino) |
| `uro:implementingBody` | uro:BuildingDetailAttribute | 福島市 (Fukushima) |
| `uro:reference` | uro:BuildingDetailAttribute | 海田町 (Kaita) |
| `uro:majorUsage` | uro:BuildingDetailAttribute | むつ市 (Mutsu) |
| `uro:groundFloorUsage` | uro:BuildingDetailAttribute | 川崎市 (Kawasaki), 大阪市 (Osaka) |
| `uro:secondFloorUsage` | uro:BuildingDetailAttribute | 川崎市 (Kawasaki), 大阪市 (Osaka) |
| `uro:thirdFloorUsage` | uro:BuildingDetailAttribute | 川崎市 (Kawasaki), 大阪市 (Osaka) |
| `uro:basementUsage` | uro:BuildingDetailAttribute | 川崎市 (Kawasaki) |
| `uro:basementFirstUsage` | uro:BuildingDetailAttribute | 大阪市 (Osaka) |
| `uro:basementSecondUsage` | uro:BuildingDetailAttribute | 大阪市 (Osaka) |
| `uro:vacancy` | uro:BuildingDetailAttribute | 福島市 (Fukushima), うきは市 (Ukiha) |
| `uro:buildingCoverageRate` | uro:BuildingDetailAttribute | 相馬市 (Soma), うきは市 (Ukiha) |
| `uro:floorAreaRate` | uro:BuildingDetailAttribute | 相馬市 (Soma), うきは市 (Ukiha) |
| `uro:note` | uro:BuildingDetailAttribute | うきは市 (Ukiha) |
| `uro:class` | uro:LargeCustomerFacilityAttribute | 相馬市 (Soma), うきは市 (Ukiha), むつ市 (Mutsu) |
| `uro:name` | uro:LargeCustomerFacilityAttribute | 久留米市 (Kurume), いの町 (Ino), 相馬市 (Soma), うきは市 (Ukiha), むつ市 (Mutsu) |
| `uro:capacity` | uro:LargeCustomerFacilityAttribute | 久留米市 (Kurume) |
| `uro:owner` | uro:LargeCustomerFacilityAttribute | 久留米市 (Kurume) |
| `uro:totalFloorArea` | uro:LargeCustomerFacilityAttribute | いの町 (Ino), うきは市 (Ukiha), むつ市 (Mutsu) |
| `uro:totalStoreFloorArea` | uro:LargeCustomerFacilityAttribute | いの町 (Ino) |
| `uro:inauguralDate` | uro:LargeCustomerFacilityAttribute | うきは市 (Ukiha) |
| `uro:yearOpened` | uro:LargeCustomerFacilityAttribute | いの町 (Ino), 相馬市 (Soma) |
| `uro:yearClosed` | uro:LargeCustomerFacilityAttribute | 相馬市 (Soma) |
| `uro:keyTenants` | uro:LargeCustomerFacilityAttribute | 久留米市 (Kurume) |
| `uro:reference` | uro:LargeCustomerFacilityAttribute | 久留米市 (Kurume) |
| `uro:appearanceSrcDescLod0` | uro:DataQualityAttribute | 三郷町 (Sango) |
| `uro:appearanceSrcDescLod1` | uro:DataQualityAttribute | 三郷町 (Sango) |
| `uro:publicSurveyDataQualityAttribute` | uro:DataQualityAttribute | 福島市 (Fukushima), 横浜市 (Yokohama), 川崎市 (Kawasaki), 大阪市 (Osaka), 久留米市 (Kurume), 三郷町 (Sango), いの町 (Ino), 相馬市 (Soma), うきは市 (Ukiha), 海田町 (Kaita), むつ市 (Mutsu) |
| `uro:srcScaleLod3` | uro:PublicSurveyDataQualityAttribute | 横浜市 (Yokohama), 大阪市 (Osaka), うきは市 (Ukiha) |
| `uro:srcScaleLod4` | uro:PublicSurveyDataQualityAttribute | 横浜市 (Yokohama) |
| `uro:publicSurveySrcDescLod3` | uro:PublicSurveyDataQualityAttribute | 横浜市 (Yokohama), 大阪市 (Osaka), うきは市 (Ukiha) |
| `uro:publicSurveySrcDescLod4` | uro:PublicSurveyDataQualityAttribute | 横浜市 (Yokohama) |

Notes:

- 5 cities are mandatory because they are the only source of at least one attribute: 福島市 (Fukushima) — implementingBody; 横浜市 (Yokohama) — srcScaleLod4, publicSurveySrcDescLod4; 川崎市 (Kawasaki) — basementUsage; 大阪市 (Osaka) — basementFirst/SecondUsage; 久留米市 (Kurume) — capacity, keyTenants.

- Smaller subsets still cover most attributes; the 5 mandatory cities alone cover 20/43.

- Detection is schema/element presence, matching the `bldgWithAttrCount` logic of `plateau_ade_analysis_v3.py` (class-scoped, so duplicate leaf names such as `totalFloorArea` under different classes are separated).

## ≤4-city recommendation (whole CityGML ZIP, no LOD4)

Prompt: 
> If I only want to download at the most 4 more cities, which ones would you recommend? Take into account that I dont necessarily want attribtues about LOD4, I prefer to download as little GB as can (while still covering the most attributes), and the cities should complement each other and my current cities to include the most attributes.

Objective: choose at most 4 additional cities to maximise distinct attributes, then minimise total download. These are additional to the six cities already analysed. Coverage is measured out of the 33 achievable non-LOD4 attributes. The 2 LOD4 attributes (`uro:srcScaleLod4`, `uro:publicSurveySrcDescLod4`) and the 8 attributes never populated in any latest dataset (`uro:majorUsage2`, `uro:detailedUsage2`, `uro:detailedUsage3`, `uro:standardFloorAreaRate`, `uro:eaveHeight`, `uro:availability`, `uro:note` [LargeCustomerFacility], `uro:tranDataAcquisition`) are excluded. Sizes are full per-city CityGML ZIPs; 25/33 is the maximum achievable with 4 cities.

### Main options

| Option | Cities | Covers | Download |
|--------|--------|:------:|---------:|
| Max coverage | うきは市 (Ukiha), 大阪市 (Osaka), 相馬市 (Soma), 久留米市 (Kurume) | 25/33 | 4.48 GB |
| Compromise | うきは市 (Ukiha), 大阪市 (Osaka), 相馬市 (Soma), 三郷町 (Sango) | 23/33 | 2.92 GB |
| Best value | 大阪市 (Osaka), 相馬市 (Soma), 古賀市 (Koga), 三郷町 (Sango) | 22/33 | 2.19 GB |

**Max-coverage set covers (25):** `uro:branchID`, `uro:partID`, `uro:serialNumberOfBuildingCertification`, `uro:groundFloorUsage`, `uro:secondFloorUsage`, `uro:thirdFloorUsage`, `uro:basementFirstUsage`, `uro:basementSecondUsage`, `uro:vacancy`, `uro:buildingCoverageRate`, `uro:floorAreaRate`, `uro:note` [BuildingDetail], `uro:class`, `uro:name`, `uro:capacity`, `uro:owner`, `uro:totalFloorArea`, `uro:inauguralDate`, `uro:yearOpened`, `uro:yearClosed`, `uro:keyTenants`, `uro:reference` [LargeCustomerFacility], `uro:publicSurveyDataQualityAttribute`, `uro:srcScaleLod3`, `uro:publicSurveySrcDescLod3`

**Max-coverage set misses (8 of the 33):** `uro:developmentArea`, `uro:implementingBody`, `uro:reference` [BuildingDetail], `uro:majorUsage`, `uro:basementUsage`, `uro:totalStoreFloorArea`, `uro:appearanceSrcDescLod0`, `uro:appearanceSrcDescLod1`

### Full Pareto frontier (coverage vs download)

| Covers | Cities | Download |
|:------:|--------|---------:|
| 25/33 | うきは市 (Ukiha), 大阪市 (Osaka), 相馬市 (Soma), 久留米市 (Kurume) | 4.48 GB |
| 24/33 | 大阪市 (Osaka), 相馬市 (Soma), 久留米市 (Kurume), 古賀市 (Koga) | 3.75 GB |
| 23/33 | うきは市 (Ukiha), 大阪市 (Osaka), 相馬市 (Soma), 三郷町 (Sango) | 2.92 GB |
| 22/33 | 大阪市 (Osaka), 相馬市 (Soma), 古賀市 (Koga), 三郷町 (Sango) | 2.19 GB |
| 21/33 | 大阪市 (Osaka), 宗像市 (Munakata), 南さつま市 (Minamisatsuma), 三郷町 (Sango) | 2.10 GB |
| 20/33 | 大阪市 (Osaka), 古賀市 (Koga), 南さつま市 (Minamisatsuma), 三郷町 (Sango) | 1.91 GB |
| 19/33 | 大阪市 (Osaka), 古賀市 (Koga), 南さつま市 (Minamisatsuma), 東温市 (Toon) | 1.88 GB |
| 18/33 | うきは市 (Ukiha), 相馬市 (Soma), 三郷町 (Sango), 海田町 (Kaita) | 1.54 GB |
| 17/33 | うきは市 (Ukiha), 古賀市 (Koga), 南さつま市 (Minamisatsuma), 三郷町 (Sango) | 1.17 GB |
| 15/33 | 相馬市 (Soma), 古賀市 (Koga), 横須賀市 (Yokosuka), 三郷町 (Sango) | 0.99 GB |
| 14/33 | 八千代市 (Yachiyo), 古賀市 (Koga), 南さつま市 (Minamisatsuma), 三郷町 (Sango) | 0.65 GB |
| 13/33 | 古賀市 (Koga), 南さつま市 (Minamisatsuma), 三郷町 (Sango), 室蘭市 (Muroran) | 0.57 GB |
| 12/33 | 古賀市 (Koga), 南さつま市 (Minamisatsuma), 三郷町 (Sango), 東温市 (Toon) | 0.42 GB |
| 11/33 | 古賀市 (Koga), 南さつま市 (Minamisatsuma), 三郷町 (Sango) | 0.33 GB |
| 10/33 | 古賀市 (Koga), 南さつま市 (Minamisatsuma), 東温市 (Toon) | 0.30 GB |
| 9/33 | 古賀市 (Koga), 南さつま市 (Minamisatsuma) | 0.22 GB |
| 8/33 | 古賀市 (Koga), 太地町 (Taiji), 東温市 (Toon) | 0.21 GB |
| 7/33 | 古賀市 (Koga), 太地町 (Taiji) | 0.12 GB |
| 6/33 | 古賀市 (Koga) | 0.10 GB |
| 4/33 | 太地町 (Taiji), 東温市 (Toon) | 0.10 GB |
| 3/33 | 太地町 (Taiji), 三条市 (Sanjo) | 0.03 GB |
| 2/33 | 太地町 (Taiji) | 0.02 GB |

Note: the two reference entries and the note entry are tagged with their parent class so they aren't confused, since those leaf names exist under multiple ADE classes.