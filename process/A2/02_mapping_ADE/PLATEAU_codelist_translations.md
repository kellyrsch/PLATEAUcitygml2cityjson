# PLATEAU Codelist Translations

Japanese-to-English translations of PLATEAU/i-UR codelists used by building-model attributes, with the attribute and parent attribute for each list.

Prompt: 
> Hi, can you translate some codelists for me and write it to a markdown file in /home/kellyrsch/mscthesis/ with the filename "PLATEAU_codelist_translations.md"? I want tables with values and descriptions and which attribute (and parent attribute) they belong to/are used with. These are the codelists that should be included at the least: [~66 lines]. 
> If you find which codelists are used for these attributes, please also include translations of those: uro:buildingStructureOrgType, uro:majorUsage, uro:majorUsage2, uro:groundFloorUsage, uro:secondFloorUsage, uro:thirdFloorUsage, uro:basementUsage, uro:basementFirstUsage, uro:basementSecondUsage. You should be able to find all codelists in the folder "C:\Users\Kelly\Documents\Geomatics\MSc_Thesis\PLATEAU_data_zips\hachioji\codelists"  or online (maybe through the API?)

> in general a remark, can you add a note when codelists are city specific (instead of general use/city independent use)? Then to answer your questions. 1, can you give a small example table with the data and about 20 rows so that i can see how the codelist is structured? 2, also use codelists that you found in other cities data. 3, i did not mean one specific key, if these codelists are unique every time include only one as example, if they are used nationwide please include all of them. 

## About this file

- Codes are strings. Leading zeros are significant: `000`, `001`, `010`, `99`, `999`.
- Each table keeps the Japanese source description alongside the English translation.
- `Scope` indicates whether a codelist is national/standard, city-specific, dataset-specific, or legacy/unreferenced.
- Unless noted otherwise, the source is the Hachioji 2025 package: `13201_hachioji-shi_pref_2025_citygml_1_op.zip` → `codelists/`.
- The `orgUsage`, `orgUsage2`, and `buildingStructureOrgType` tables come from the Matsuyama 2020 package: `38201_matsuyama-shi_city_2020_citygml_7_op.zip` → `codelists/`.

## Scope legend

| Scope | Meaning |
|---|---|
| National / standard | General i-UR/PLATEAU codelist; not city-specific. |
| City-specific | Codes defined by a municipality. The same code can mean something different in another city. |
| Dataset-specific | Values tied to a particular dataset, such as river names or local hazard descriptions. |
| Legacy / unreferenced | Present in the package but not referenced by the current i-UR 3.2 schema. |

## Attribute path examples

- `bldg:Building/uro:buildingDetailAttribute/uro:BuildingDetailAttribute/uro:urbanPlanType`
- `bldg:Building/uro:buildingIDAttribute/uro:BuildingIDAttribute/uro:city`
- `bldg:Building/uro:bldgDataQualityAttribute/uro:DataQualityAttribute/uro:geometrySrcDescLod1`
- `bldg:Building/uro:bldgDataQualityAttribute/uro:DataQualityAttribute/uro:publicSurveyDataQualityAttribute/uro:PublicSurveyDataQualityAttribute/uro:srcScaleLod1`
- `bldg:Building/uro:bldgDisasterRiskAttribute/uro:RiverFloodingRiskAttribute/uro:rank`
- `bldg:Building/uro:bldgKeyValuePairAttribute/uro:KeyValuePairAttribute/uro:key`

## Mapping overview

| Codelist | Scope | Attribute | Parent attribute | Source |
|---|---|---|---|---|
| `Common_localPublicAuthorities.xml` | National / standard | `uro:prefecture`, `uro:city` | `uro:BuildingIDAttribute` | Hachioji 2025 (20-row example; full list has 2,014 entries) |
| `Common_urbanPlanType.xml` | National / standard | `uro:urbanPlanType` (`[0..1]`) | `uro:BuildingDetailAttribute` | Hachioji 2025 |
| `Common_areaClassificationType.xml` | National / standard | `uro:areaClassificationType` (`[0..1]`) | `uro:BuildingDetailAttribute` | Hachioji 2025 |
| `Common_districtsAndZonesType.xml` | National / standard | `uro:districtsAndZonesType` (`[0..*]`) | `uro:BuildingDetailAttribute` | Hachioji 2025 |
| `Common_landUseType.xml` | National / standard | `uro:landUseType` (`[0..1]`) | `uro:BuildingDetailAttribute` | Hachioji 2025 |
| `Building_usage.xml` | National / standard | `bldg:usage` (`[0..*]`) | `bldg:_AbstractBuilding` | Hachioji 2025 |
| `BuildingDetailAttribute_buildingStructureType.xml` | National / standard | `uro:buildingStructureType` (`[0..1]`) | `uro:BuildingDetailAttribute` | Hachioji 2025 |
| `BuildingDetailAttribute_buildingStructureOrgType.xml` | City-specific | `uro:buildingStructureOrgType` (`[0..1]`) | `uro:BuildingDetailAttribute` | Matsuyama 2020 |
| `BuildingDetailAttribute_fireproofStructureType.xml` | National / standard | `uro:fireproofStructureType` (`[0..1]`) | `uro:BuildingDetailAttribute` | Hachioji 2025 |
| `BuildingDetailAttribute_orgUsage.xml` | City-specific | `uro:orgUsage` (`[0..1]`) | `uro:BuildingDetailAttribute` | Matsuyama 2020 |
| `BuildingDetailAttribute_orgUsage2.xml` | City-specific | `uro:orgUsage2` (`[0..1]`) | `uro:BuildingDetailAttribute` | Matsuyama 2020 |
| `BuildingDetailAttribute_detailedUsage.xml` | National / standard (locally adaptable) | `uro:detailedUsage` (`[0..1]`) | `uro:BuildingDetailAttribute` | Hachioji 2025 |
| `BuildingDetailAttribute_vacancy.xml` | National / standard | `uro:vacancy` (`[0..1]`) | `uro:BuildingDetailAttribute` | Hachioji 2025 |
| `DataQualityAttribute_geometrySrcDesc.xml` | National / standard | `uro:geometrySrcDescLod0`, `Lod1`, `Lod2`, `Lod3`, `Lod4` (`[0..*]`) | `uro:DataQualityAttribute` | Hachioji 2025 |
| `DataQualityAttribute_thematicSrcDesc.xml` | National / standard | `uro:thematicSrcDesc` (`[0..*]`) | `uro:DataQualityAttribute` | Hachioji 2025 |
| `DataQualityAttribute_appearanceSrcDesc.xml` | National / standard | `uro:appearanceSrcDescLod0`, `Lod1`, `Lod2`, `Lod3`, `Lod4` (`[0..*]`) | `uro:DataQualityAttribute` | Hachioji 2025 |
| `Building_lodType.xml` | National / standard | `uro:lodType` (`[0..*]`) | `uro:DataQualityAttribute` | Hachioji 2025 |
| `DataQualityAttribute_lod1HeightType.xml` | National / standard | `uro:lod1HeightType` (`[0..1]`) | `uro:DataQualityAttribute` | Hachioji 2025 |
| `PublicSurveyDataQualityAttribute_publicSurveySrcDesc.xml` | National / standard | `uro:publicSurveySrcDescLod0`, `Lod1`, `Lod2`, `Lod3`, `Lod4` (`[0..*]`) | `uro:PublicSurveyDataQualityAttribute` | Hachioji 2025 |
| `PublicSurveyDataQualityAttribute_srcScale.xml` | National / standard | `uro:srcScaleLod0`, `Lod1`, `Lod2`, `Lod3`, `Lod4` (`[0..1]` each) | `uro:PublicSurveyDataQualityAttribute` | Hachioji 2025 |
| `PublicSurveyDataQualityAttribute_geometrySrcDesc.xml` | Legacy / unreferenced | Not referenced by the i-UR 3.2 `PublicSurveyDataQualityAttributeType` | — | Hachioji 2025 |
| `RiverFloodingRiskAttribute_rank.xml` | National / standard | `uro:rank` (`[0..1]`) | `uro:RiverFloodingRiskAttribute` | Hachioji 2025 |
| `TsunamiRiskAttribute_rank.xml` | National / standard | `uro:rank` (`[0..1]`) | `uro:TsunamiRiskAttribute` | Hachioji 2025 |
| `TsunamiRiskAttribute_rankOrg.xml` | National / standard (legacy rank list) | `uro:rankOrg` (`[0..1]`) | `uro:TsunamiRiskAttribute` | Hachioji 2025 |
| `HighTideRiskAttribute_rank.xml` | National / standard | `uro:rank` (`[0..1]`) | `uro:HighTideRiskAttribute` | Hachioji 2025 |
| `InlandFloodingRiskAttribute_rank.xml` | National / standard | `uro:rank` (`[0..1]`) | `uro:InlandFloodingRiskAttribute` | Hachioji 2025 |
| `ReservoirFloodingRiskAttribute_rank.xml` | National / standard | `uro:rank` (`[0..1]`) | `uro:ReservoirFloodingRiskAttribute` | Hachioji 2025 |
| `RiverFloodingRiskAttribute_description.xml` | Dataset-specific | `uro:description` (`[1..1]`) | `uro:RiverFloodingRiskAttribute` | Hachioji 2025 |
| `TsunamiRiskAttribute_description.xml` | Dataset-specific | `uro:description` (`[1..1]`) | `uro:TsunamiRiskAttribute` | Hachioji 2025 |
| `HighTideRiskAttribute_description.xml` | Dataset-specific | `uro:description` (`[1..1]`) | `uro:HighTideRiskAttribute` | Hachioji 2025 |
| `LandSlideRiskAttribute_description.xml` | National / standard | `uro:description` (`[1..1]`) | `uro:LandSlideRiskAttribute` | Hachioji 2025 |
| `LandSlideRiskAttribute_areaType.xml` | National / standard | `uro:areaType` (`[1..1]`) | `uro:LandSlideRiskAttribute` | Hachioji 2025 |
| `RiverFloodingRiskAttribute_adminType.xml` | National / standard | `uro:adminType` (`[1..1]`) | `uro:RiverFloodingRiskAttribute` | Hachioji 2025 |
| `RiverFloodingRiskAttribute_scale.xml` | National / standard | `uro:scale` (`[1..1]`) | `uro:RiverFloodingRiskAttribute` | Hachioji 2025 |
| `KeyValuePairAttribute_key.xml` | City-specific | `uro:key` (`[1..1]`) | `uro:KeyValuePairAttribute` | Hachioji 2025 |
| `KeyValuePairAttribute_key100.xml` | City-specific example | `uro:codeValue` (`[1..1]`) | `uro:KeyValuePairAttribute` | Hachioji 2025 |
| `FacilityTypeAttribute_class.xml` | National / standard | `uro:class` (`[0..1]`) | `uro:FacilityTypeAttribute` | Hachioji 2025 |

## 1. Common / building identity

### `Common_localPublicAuthorities.xml`

- **Attribute:** `uro:prefecture`, `uro:city`
- **Parent:** `uro:BuildingIDAttribute`
- **Container:** `uro:buildingIDAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025 (20-row example; full list has 2,014 entries)
- **Note:** The code is 2-digit at prefecture level and 5-digit at municipality/ward level; `99999` means unknown.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `01` | 北海道 | Hokkaido | Prefecture-level code |
| `01100` | 北海道札幌市 | Sapporo, Hokkaido | City code |
| `01101` | 北海道札幌市中央区 | Chuo Ward, Sapporo | Ward code |
| `01102` | 北海道札幌市北区 | Kita Ward, Sapporo | Ward code |
| `01103` | 北海道札幌市東区 | Higashi Ward, Sapporo | Ward code |
| `01104` | 北海道札幌市白石区 | Shiroishi Ward, Sapporo | Ward code |
| `01105` | 北海道札幌市豊平区 | Toyohira Ward, Sapporo | Ward code |
| `01106` | 北海道札幌市南区 | Minami Ward, Sapporo | Ward code |
| `01107` | 北海道札幌市西区 | Nishi Ward, Sapporo | Ward code |
| `01108` | 北海道札幌市厚別区 | Atsubetsu Ward, Sapporo | Ward code |
| `01109` | 北海道札幌市手稲区 | Teine Ward, Sapporo | Ward code |
| `01110` | 北海道札幌市清田区 | Kiyota Ward, Sapporo | Ward code |
| `01202` | 北海道函館市 | Hakodate, Hokkaido | City code |
| `01203` | 北海道小樽市 | Otaru, Hokkaido | City code |
| `01204` | 北海道旭川市 | Asahikawa, Hokkaido | City code |
| `13` | 東京都 | Tokyo Metropolis | Prefecture-level code |
| `13101` | 東京都千代田区 | Chiyoda Ward, Tokyo | Ward code |
| `13102` | 東京都中央区 | Chuo Ward, Tokyo | Ward code |
| `13103` | 東京都港区 | Minato Ward, Tokyo | Ward code |
| `99999` | 不明 | Unknown | Unknown / not applicable |

### `Common_urbanPlanType.xml`

- **Attribute:** `uro:urbanPlanType` (`[0..1]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `21` | 都市計画区域 | Urban planning area | — |
| `26` | 準都市計画区域 | Quasi-urban planning area | — |
| `27` | 都市計画区域外 | Outside urban planning area | — |

### `Common_areaClassificationType.xml`

- **Attribute:** `uro:areaClassificationType` (`[0..1]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `22` | 市街化区域 | Urbanization promotion area | — |
| `23` | 市街化調整区域 | Urbanization control area | — |
| `99` | 不明 | Unknown | — |

### `Common_districtsAndZonesType.xml`

- **Attribute:** `uro:districtsAndZonesType` (`[0..*]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `0` | 用途地域の指定をしない区域 | Area where no use district is designated | — |
| `1` | 第1種低層住居専用地域 | Category 1 low-rise exclusive residential district | — |
| `2` | 第2種低層住居専用地域 | Category 2 low-rise exclusive residential district | — |
| `3` | 第1種中高層住居専用地域 | Category 1 medium-high-rise exclusive residential district | — |
| `4` | 第2種中高層住居専用地域 | Category 2 medium-high-rise exclusive residential district | — |
| `5` | 第1種住居地域 | Category 1 residential district | — |
| `6` | 第2種住居地域 | Category 2 residential district | — |
| `7` | 準住居地域 | Quasi-residential district | — |
| `8` | 田園住居地域 | Rural residential district | — |
| `9` | 近隣商業地域 | Neighborhood commercial district | — |
| `10` | 商業地域 | Commercial district | — |
| `11` | 準工業地域 | Quasi-industrial district | — |
| `12` | 工業地域 | Industrial district | — |
| `13` | 工業専用地域 | Exclusive industrial district | — |
| `14` | 特別用途地区 | Special use district | — |
| `15` | 特定用途制限地域 | Specified use restriction area | — |
| `16` | 特例容積率適用地区 | Special floor-area-ratio application district | — |
| `17` | 高層住居誘導地区 | High-rise residential promotion district | — |
| `18` | 高度地区 | Height district | — |
| `19` | 高度利用地区 | High-level use district | — |
| `20` | 特定街区 | Specified block | — |
| `21` | 都市再生特別地区 | Special urban renaissance district | — |
| `22` | 居住調整地域 | Residential adjustment area | — |
| `23` | 特定用途誘導地区 | Specified use promotion district | — |
| `24` | 防火地域 | Fire prevention district | — |
| `25` | 準防火地域 | Quasi-fire prevention district | — |
| `26` | 特定防災街区整備地区 | Specified disaster prevention block improvement district | — |
| `27` | 景観地区 | Landscape district | — |
| `28` | 風致地区 | Scenic district | — |
| `29` | 駐車場整備地区 | Parking lot development district | — |
| `30` | 臨港地区 | Port district | — |
| `31` | 歴史的風土特別保存地区 | Special preservation district for historic landscape | — |
| `32` | 第1種歴史的風土保存地区 | Category 1 historic landscape preservation district | — |
| `33` | 第2種歴史的風土保存地区 | Category 2 historic landscape preservation district | — |
| `34` | 緑地保全地域 | Green space conservation area | — |
| `35` | 特別緑地保全地区 | Special green space conservation district | — |
| `36` | 緑化地域 | Greening area | — |
| `37` | 流通業務地区 | Distribution business district | — |
| `38` | 生産緑地地区 | Productive green district | — |
| `39` | 伝統的建造物群保存地区 | Preservation district for groups of traditional buildings | — |
| `40` | 航空機騒音障害防止地区 | Aircraft noise prevention district | — |
| `41` | 航空機騒音障害防止特別地区 | Special aircraft noise prevention district | — |
| `42` | 居住環境向上用途誘導地区 | Residential environment improvement use promotion district | — |

### `Common_landUseType.xml`

- **Attribute:** `uro:landUseType` (`[0..1]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `201` | 田（水田） | Paddy field (rice paddy) | — |
| `202` | 畑（畑、樹園地、採草地、養鶏（牛・豚）場） | Field (dry field, orchard, meadow, livestock farm) | — |
| `203` | 山林（樹林地） | Mountain forest (woodland) | — |
| `204` | 水面（河川水面、湖沼、ため池、用水路、濠、運河水面） | Water surface (river, lake, reservoir, irrigation canal, moat, canal) | — |
| `205` | その他自然地（原野・牧野、荒れ地（耕作放棄地等自然的状況のもの）、低湿地、河川敷・河原、海浜、湖岸） | Other natural land (wilderness/pasture, abandoned land, low wetland, riverbed/floodplain, beach, lakeshore) | — |
| `211` | 住宅用地（住宅、共同住宅、店舗等併用住宅、店舗等併用共同住宅、作業所併用住宅） | Residential land (house, apartment, shop-residence, shop-apartment, workshop-residence) | — |
| `212` | 商業用地（業務施設、商業施設、宿泊施設、商業系複合施設） | Commercial land (business, commercial, accommodation, commercial complex) | — |
| `213` | 工業用地（工場） | Industrial land (factory) | — |
| `219` | 農林漁業施設用地（農林漁業用施設） | Agriculture/forestry/fishery facility land | — |
| `214` | 公益施設用地（官公庁施設、文教厚生施設、供給処理施設） | Public facility land (government office, education/welfare, utility) | — |
| `215` | 道路用地（道路、駅前広場、私有地内に存在する沿道用途の「私道」または、私有地の一部分であるものの公共の通行に供されている土地の部分） | Road land (road, station square, private road, etc.) | — |
| `216` | 交通施設用地（運輸倉庫施設） | Transportation facility land (transport/warehouse facility) | — |
| `217` | 公共空地（公園・緑地、広場、運動場、墓園） | Public open space (park/green space, plaza, sports ground, cemetery) | — |
| `218` | その他公的施設用地（防衛施設用地） | Other public facility land (defense facility land) | — |
| `220` | その他①（ゴルフ場） | Other 1 (golf course) | — |
| `221` | その他②（太陽光発電のシステムを直接整備している土地） | Other 2 (land with directly installed solar power system) | — |
| `222` | その他③（平面駐車場） | Other 3 (surface parking lot) | — |
| `223` | その他④（その他①～③以外の用途に供されている都市的土地利用（建物跡地、資材置場、改変工事中の土地）、法面（道路、造成地等の主利用に含まれない法面）） | Other 4 (building site after demolition, material storage, land under modification, slopes, etc.) | — |
| `224` | 低未利用土地（用途に供されていない空地、空家・空き店舗・空施設の存する土地等） | Low/unused land (vacant land, land with vacant houses/shops/facilities, etc.) | — |
| `231` | 不明 | Unknown | — |
| `251` | 可住地 | Habitable land | — |
| `252` | 非可住地 | Non-habitable land | — |
| `260` | 農地（田、畑の区分がない） | Agricultural land (no paddy/field distinction) | — |
| `261` | 宅地（住宅用地、商業用地等の区分が無い） | Residential land (no residential/commercial distinction) | — |
| `262` | 道路・鉄軌道敷（道路と交通施設用地が混在） | Road/railway land (mixed road and transportation land) | — |
| `263` | 空地（その他①～④の区分が無い） | Open land (no Other 1-4 distinction) | — |

## 2. Building detail and usage

### `Building_usage.xml`

- **Attribute:** `bldg:usage` (`[0..*]`)
- **Parent:** `bldg:_AbstractBuilding`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `401` | 業務施設 | Business facility | — |
| `402` | 商業施設 | Commercial facility | — |
| `403` | 宿泊施設 | Accommodation facility | — |
| `404` | 商業系複合施設 | Commercial complex | — |
| `411` | 住宅 | House | — |
| `412` | 共同住宅 | Apartment building | — |
| `413` | 店舗等併用住宅 | Shop-residence | — |
| `414` | 店舗等併用共同住宅 | Shop-apartment | — |
| `415` | 作業所併用住宅 | Workshop-residence | — |
| `421` | 官公庁施設 | Government office | — |
| `422` | 文教厚生施設 | Education and welfare facility | — |
| `431` | 運輸倉庫施設 | Transport and warehouse facility | — |
| `441` | 工場 | Factory | — |
| `451` | 農林漁業用施設 | Agriculture/forestry/fishery facility | — |
| `452` | 供給処理施設 | Utility/supply and treatment facility | — |
| `453` | 防衛施設 | Defense facility | — |
| `454` | その他 | Other | — |
| `461` | 不明 | Unknown | — |

### `BuildingDetailAttribute_buildingStructureType.xml`

- **Attribute:** `uro:buildingStructureType` (`[0..1]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `601` | 木造・土蔵造 | Wooden / earthen storehouse construction | — |
| `602` | 鉄骨鉄筋コンクリート造 | Steel-reinforced concrete (SRC) | — |
| `603` | 鉄筋コンクリート造 | Reinforced concrete (RC) | — |
| `604` | 鉄骨造 | Steel frame | — |
| `605` | 軽量鉄骨造 | Light-gauge steel frame | — |
| `606` | レンガ造・コンクリートブロック造・石造 | Brick / concrete block / stone | — |
| `610` | 非木造 | Non-wooden | — |
| `611` | 不明 | Unknown | — |

### `BuildingDetailAttribute_buildingStructureOrgType.xml`

- **Attribute:** `uro:buildingStructureOrgType` (`[0..1]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** City-specific
- **Source:** Matsuyama 2020
- **Note:** City-specific structure codes. Do not assume Hachioji uses the same codes.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 木造・土蔵造 | Wooden / earthen storehouse construction | — |
| `2` | 鉄骨鉄筋コンクリート造 | Steel-reinforced concrete (SRC) | — |
| `3` | 鉄筋コンクリート造 | Reinforced concrete (RC) | — |
| `4` | 鉄骨造 | Steel frame | — |
| `5` | 軽量鉄骨造 | Light-gauge steel frame | — |
| `6` | れんが造・コンクリートブロック造・石造 | Brick / concrete block / stone | — |
| `7` | 不明 | Unknown | — |

### `BuildingDetailAttribute_fireproofStructureType.xml`

- **Attribute:** `uro:fireproofStructureType` (`[0..1]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1001` | 耐火 | Fireproof | — |
| `1002` | 準耐火造 | Semi-fireproof construction | — |
| `1003` | その他 | Other | — |
| `1011` | 不明 | Unknown | — |

### `BuildingDetailAttribute_orgUsage.xml`

- **Attribute:** `uro:orgUsage` (`[0..1]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** City-specific
- **Source:** Matsuyama 2020
- **Note:** City-specific usage codes. Do not assume Hachioji uses the same codes.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 業務施設 | Business facility | — |
| `2` | 商業施設 | Commercial facility | — |
| `3` | 宿泊施設 | Accommodation facility | — |
| `4` | 商業系用途複合施設 | Commercial-use complex | — |
| `5` | 住宅 | House | — |
| `6` | 共同住宅 | Apartment building | — |
| `7` | 店舗等併用住宅 | Shop-residence | — |
| `8` | 店舗等併用共同住宅 | Shop-apartment | — |
| `9` | 作業所併用住宅 | Workshop-residence | — |
| `10` | 官公庁施設 | Government office | — |
| `11` | 文教厚生施設 | Education and welfare facility | — |
| `12` | 運輸倉庫施設 | Transport and warehouse facility | — |
| `13` | 工場 | Factory | — |
| `14` | 農林漁業用施設 | Agriculture/forestry/fishery facility | — |
| `15` | 供給処理施設 | Utility/supply and treatment facility | — |
| `16` | 防衛施設 | Defense facility | — |
| `17` | その他 | Other | — |
| `18` | 不明 | Unknown | — |

### `BuildingDetailAttribute_orgUsage2.xml`

- **Attribute:** `uro:orgUsage2` (`[0..1]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** City-specific
- **Source:** Matsuyama 2020
- **Note:** City-specific usage codes. Do not assume Hachioji uses the same codes.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `10` | 業務施設 | Business facility | — |
| `21` | 商業施設(1)百貨店、小売店、卸売店、ガソリンスタンド等 | Commercial (1): department store, retail shop, wholesale shop, gas station, etc. | — |
| `22` | 商業施設(2)食堂、喫茶店、弁当屋・宅配等 | Commercial (2): restaurant, coffee shop, bento shop/delivery, etc. | — |
| `23` | 商業施設(3)理容店、美容院、レンタル業、宴会場、結婚式場、習い事教室、予備校、自動車教習所、住宅展示場、その他のサービス施設 | Commercial (3): barber, beauty salon, rental, banquet hall, wedding hall, lessons, prep school, driving school, housing exhibition, other services | — |
| `24` | 商業施設(4)料理店、キャバレー、クラブ、バー、飲み屋等 | Commercial (4): restaurant, cabaret, club, bar, pub, etc. | — |
| `25` | 商業施設(5)劇場、映画館等 | Commercial (5): theater, cinema, etc. | — |
| `26` | 商業施設(6)ボーリング場、バッティングセンター、ゴルフ練習場、フィットネス、カラオケボックス、インターネットカフェ等 | Commercial (6): bowling alley, batting center, golf range, fitness, karaoke box, internet cafe, etc. | — |
| `27` | 商業施設(7)マージャン屋、パチンコ屋、馬券・車券発売所等 | Commercial (7): mahjong parlor, pachinko parlor, betting ticket outlet, etc. | — |
| `30` | 宿泊施設 | Accommodation facility | — |
| `40` | 商業系用途複合施設 | Commercial-use complex | — |
| `50` | 住宅 | House | — |
| `60` | 共同住宅 | Apartment building | — |
| `70` | 店舗等併用住宅 | Shop-residence | — |
| `80` | 店舗等併用共同住宅 | Shop-apartment | — |
| `90` | 作業所併用住宅 | Workshop-residence | — |
| `100` | 官公庁施設 | Government office | — |
| `111` | 文教厚生施設(1)大学、高等専門学校、各種学校、公的研究所等 | Education/welfare (1): university, technical college, vocational school, public research institute, etc. | — |
| `112` | 文教厚生施設(2)小・中・高等学校、保育所等 | Education/welfare (2): elementary/junior/senior high school, nursery, etc. | — |
| `113` | 文教厚生施設(3)図書館、博物館、公会堂、集会場、動物園等 | Education/welfare (3): library, museum, public hall, assembly hall, zoo, etc. | — |
| `114` | 文教厚生施設(4)体育館、水泳場、野球場、陸上競技場その他のスポーツ施設（主に公共施設） | Education/welfare (4): gym, pool, baseball stadium, athletics stadium, other sports facilities | — |
| `115` | 文教厚生施設(5)病院 | Education/welfare (5): hospital | — |
| `116` | 文教厚生施設(6)診療所、老人ホーム、公衆浴場、公衆便所等 | Education/welfare (6): clinic, nursing home, public bath, public toilet, etc. | — |
| `117` | 文教厚生施設(7)神社、寺院、教会等 | Education/welfare (7): shrine, temple, church, etc. | — |
| `121` | 運輸倉庫施設(1)駅舎、電車車庫、バスターミナル、港湾・空港施設等 | Transport/warehouse (1): station building, train depot, bus terminal, port/airport facility, etc. | — |
| `122` | 運輸倉庫施設(2)卸売市場、倉庫、トラックターミナル等 | Transport/warehouse (2): wholesale market, warehouse, truck terminal, etc. | — |
| `123` | 運輸倉庫施設(3)立体駐車場、駐輪施設等 | Transport/warehouse (3): multi-storey parking, bicycle parking, etc. | — |
| `131` | 工場(1)危険物の製造、液化ガスの製造、塩素･臭素等の製造、肥料の製造、製紙、製革、アスファルトの精製、セメントの製造、金属の溶融等（準工業地域において立地不可） | Factory (1): dangerous goods, liquefied gas, chlorine, fertilizer, paper, leather, asphalt, cement, metal melting, etc. | — |
| `132` | 工場(2)原動機を使用する150m2を超える工場、引火性溶剤を用いるドライクリーニング、原動機を使用する岩石の粉砕、レディミクストコンクリートの製造、陶磁器・ガラスの製造等（商業地域において立地不可） | Factory (2): factory over 150 m2 using motive power, dry cleaning with flammable solvent, rock crushing, ready-mixed concrete, ceramics/glass, etc. | — |
| `133` | 工場(3)原動機を使用する50m2を超える工場、原動機を使用する魚肉の練製品の製造･セメント製品の製造･金属の加工・印刷、木工所、めっき等（住居地域において立地不可） | Factory (3): factory over 50 m2 using motive power, fish paste products, cement products, metal processing/printing, woodworking, plating, etc. | — |
| `134` | 工場(4)50m2以内のパン屋、米屋、豆腐屋、菓子屋その他これらに類する食品製造業を営む工場　等 | Factory (4): bakery, rice shop, tofu shop, confectionery, and similar food manufacturing within 50 m2 | — |
| `135` | 工場(5)自動車修理工場 | Factory (5): auto repair shop | — |
| `140` | 農林漁業用施設 | Agriculture/forestry/fishery facility | — |
| `150` | 供給処理施設 | Utility/supply and treatment facility | — |
| `160` | 防衛施設 | Defense facility | — |
| `170` | その他 | Other | — |
| `180` | 不明 | Unknown | — |

### `BuildingDetailAttribute_detailedUsage.xml`

- **Attribute:** `uro:detailedUsage` (`[0..1]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard (locally adaptable)
- **Source:** Hachioji 2025
- **Note:** The specification provides this as a base list; a municipality may adapt it.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1110` | 官公庁施設 | Government office | — |
| `1121` | 教育施設 | Educational facility | — |
| `1122` | 文化施設 | Cultural facility | — |
| `1123` | 宗教施設 | Religious facility | — |
| `1131` | 医療施設 | Medical facility | — |
| `1132` | 厚生施設 | Welfare facility | — |
| `1141` | 供給施設 | Supply facility | — |
| `1142` | 処理施設 | Treatment facility | — |
| `1210` | 事務所建築物 | Office building | — |
| `1221` | 商業施設 | Commercial facility | — |
| `1222` | 公衆浴場等 | Public bath, etc. | — |
| `1230` | 住商併用建物 | Combined residential/commercial building | — |
| `1241` | 宿泊施設 | Accommodation facility | — |
| `1242` | 遊興施設 | Entertainment facility | — |
| `1251` | スポーツ施設 | Sports facility | — |
| `1252` | 興行施設 | Performance/entertainment venue | — |
| `1310` | 独立住宅 | Detached house | — |
| `1320` | 集合住宅 | Apartment building | — |
| `1410` | 専用工場 | Dedicated factory | — |
| `1420` | 住居併用工場 | Factory with residence | — |
| `1431` | 運輸施設等 | Transport facility, etc. | — |
| `1432` | 倉庫施設等 | Warehouse facility, etc. | — |
| `1500` | 農林漁業施設 | Agriculture/forestry/fishery facility | — |
| `2101` | 屋外利用地・仮設建物(太陽光発電) | Outdoor-use land / temporary building (solar power) | — |
| `2102` | 屋外利用地・仮設建物(屋外駐車場) | Outdoor-use land / temporary building (outdoor parking) | — |
| `2103` | 屋外利用地・仮設建物(その他) | Outdoor-use land / temporary building (other) | — |
| `3001` | 公園、運動場等(ゴルフ場) | Park, sports ground, etc. (golf course) | — |
| `3002` | 公園、運動場等(その他) | Park, sports ground, etc. (other) | — |
| `4000` | 未利用地等 | Unused land, etc. | — |
| `5100` | 道路 | Road | — |
| `5200` | 鉄道・港湾等 | Railway, port, etc. | — |
| `6110` | 田 | Paddy field | — |
| `6120` | 畑 | Field | — |
| `6130` | 樹園地 | Orchard | — |
| `6200` | 採草放牧地 | Meadow/grazing land | — |
| `7000` | 水面・河川・水路 | Water surface, river, canal | — |
| `8000` | 原野 | Wilderness | — |
| `9000` | 森林 | Forest | — |
| `2200` | その他 | Other | — |
| `0` | 不明 | Unknown | — |
| `90` | 不整合 | Inconsistent | — |

### `BuildingDetailAttribute_vacancy.xml`

- **Attribute:** `uro:vacancy` (`[0..1]`)
- **Parent:** `uro:BuildingDetailAttribute`
- **Container:** `uro:buildingDetailAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 空き家 | Vacant house | — |
| `0` | 空き家以外 | Not vacant | — |

## 3. Data quality

### `DataQualityAttribute_geometrySrcDesc.xml`

- **Attribute:** `uro:geometrySrcDescLod0`, `Lod1`, `Lod2`, `Lod3`, `Lod4` (`[0..*]`)
- **Parent:** `uro:DataQualityAttribute`
- **Container:** `uro:bldgDataQualityAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `000` | 公共測量成果 | Public survey result | — |
| `101` | （公共測量ではない）現地測量の測量成果 | Field survey result (not public survey) | — |
| `102` | （公共測量ではない）UAV写真測量の測量成果 | UAV photogrammetry result (not public survey) | — |
| `103` | （公共測量ではない）空中写真測量の測量成果 | Aerial photogrammetry result (not public survey) | — |
| `104` | （公共測量ではない）既成図数値化の測量成果 | Digitization of existing maps (not public survey) | — |
| `105` | （公共測量ではない）修正測量の測量成果 | Revision survey result (not public survey) | — |
| `106` | （公共測量ではない）写真地図作成の測量成果 | Photomap creation result (not public survey) | — |
| `107` | （公共測量ではない）地図編集の測量成果 | Map editing result (not public survey) | — |
| `108` | （公共測量ではない）地上レーザ測量の測量成果 | Terrestrial laser scanning result (not public survey) | — |
| `109` | （公共測量ではない）UAV写真点群測量の測量成果 | UAV photogrammetric point cloud survey result (not public survey) | — |
| `110` | （公共測量ではない）UAVレーザ測量の測量成果 | UAV laser scanning result (not public survey) | — |
| `111` | （公共測量ではない）車載写真レーザ測量の測量成果 | Mobile mapping laser survey result (not public survey) | — |
| `112` | （公共測量ではない）航空レーザ測量の測量成果 | Airborne laser scanning result (not public survey) | — |
| `113` | （公共測量ではない）航空レーザ測深測量の測量成果 | Airborne laser bathymetric survey result (not public survey) | — |
| `114` | （公共測量ではない）路線測量の測量成果 | Route survey result (not public survey) | — |
| `115` | （公共測量ではない）河川測量の測量成果 | River survey result (not public survey) | — |
| `116` | （公共測量ではない）用地測量の測量成果 | Land acquisition survey result (not public survey) | — |
| `117` | （公共測量ではない）その他の応用測量の測量成果 | Other applied survey result (not public survey) | — |
| `118` | （公共測量ではない）LidarSLAM計測の測量成果 | LiDAR SLAM survey result (not public survey) | — |
| `119` | （公共測量ではない）高密度航空レーザ測量の測量成果 | High-density airborne laser scanning result (not public survey) | — |
| `120` | （公共測量ではない）写真点群測量の測量成果 | Photogrammetric point cloud survey result (not public survey) | — |
| `121` | （公共測量ではない）三次元数値図化の測量成果 | 3D digital mapping result (not public survey) | — |
| `201` | 都市計画基礎調査 | Urban planning basic survey | — |
| `202` | 都市計画図書 | Urban planning document | — |
| `300` | 台帳 | Register | — |
| `301` | 道路台帳 | Road register | — |
| `400` | その他のGISデータ | Other GIS data | — |
| `500` | BIMモデル、CADデータ、設計図、完成図、一般図（平面図、配置図、断面図等） | BIM model, CAD data, design drawing, as-built drawing, general drawing | — |
| `700` | その他の資料 | Other materials | — |
| `801` | 現地調査 | Field survey | — |
| `803` | GISデータ演算 | GIS data operation | — |
| `901` | 推定 | Estimated | — |
| `999` | 未作成 | Not created | — |

### `DataQualityAttribute_thematicSrcDesc.xml`

- **Attribute:** `uro:thematicSrcDesc` (`[0..*]`)
- **Parent:** `uro:DataQualityAttribute`
- **Container:** `uro:bldgDataQualityAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `000` | 公共測量成果又は基本測量成果 | Public survey result or basic survey result | — |
| `022` | 基盤地図情報 | Fundamental geospatial data | — |
| `023` | 数値地形図データ | Digital topographic map data | — |
| `100` | 公共測量成果又は基本測量成果ではない測量成果 | Survey result other than public/basic survey | — |
| `201` | 都市計画基礎調査 | Urban planning basic survey | — |
| `202` | 都市計画図書 | Urban planning document | — |
| `300` | 台帳 | Register | — |
| `301` | 道路台帳 | Road register | — |
| `400` | その他のGISデータ | Other GIS data | — |
| `500` | BIMモデル、CADデータ、設計図、完成図、一般図（平面図、配置図、断面図等） | BIM model, CAD data, design drawing, as-built drawing, general drawing | — |
| `600` | 統計データ | Statistical data | — |
| `701` | 建築計画概要書 | Building plan summary | — |
| `700` | その他の資料 | Other materials | — |
| `801` | 現地調査 | Field survey | — |
| `802` | 写真判読 | Photo interpretation | — |
| `803` | GISデータ演算 | GIS data operation | — |
| `999` | 未作成 | Not created | — |
| `898` | 不明 | Unknown | — |

### `DataQualityAttribute_appearanceSrcDesc.xml`

- **Attribute:** `uro:appearanceSrcDescLod0`, `Lod1`, `Lod2`, `Lod3`, `Lod4` (`[0..*]`)
- **Parent:** `uro:DataQualityAttribute`
- **Container:** `uro:bldgDataQualityAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 空中写真 | Aerial photograph | — |
| `2` | 衛星写真 | Satellite photograph | — |
| `3` | 車載写真レーザ測量システムにより撮影した写真 | Photograph taken by mobile mapping laser survey system | — |
| `4` | 手持ちカメラにより撮影した写真 | Photograph taken with handheld camera | — |
| `5` | 疑似テクスチャ | Pseudo-texture | — |
| `99` | 未作成 | Not created | — |
| `88` | 不明 | Unknown | — |

### `Building_lodType.xml`

- **Attribute:** `uro:lodType` (`[0..*]`)
- **Parent:** `uro:DataQualityAttribute`
- **Container:** `uro:bldgDataQualityAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `2.0` | LOD2.0 | LOD2.0 | — |
| `2.1` | LOD2.1 | LOD2.1 | — |
| `2.2` | LOD2.2 | LOD2.2 | — |
| `3.0` | LOD3.0 | LOD3.0 | — |
| `3.1` | LOD3.1 | LOD3.1 | — |
| `3.2` | LOD3.2 | LOD3.2 | — |
| `3.3` | LOD3.3 | LOD3.3 | — |
| `4.0` | LOD4.0 | LOD4.0 | — |
| `4.1` | LOD4.1 | LOD4.1 | — |
| `4.2` | LOD4.2 | LOD4.2 | — |
| `8` | 不明 | Unknown | — |

### `DataQualityAttribute_lod1HeightType.xml`

- **Attribute:** `uro:lod1HeightType` (`[0..1]`)
- **Parent:** `uro:DataQualityAttribute`
- **Container:** `uro:bldgDataQualityAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 点群から取得_最高高さ | From point cloud: maximum height | — |
| `2` | 点群から取得_中央値 | From point cloud: median | — |
| `3` | 点群から取得_平均値 | From point cloud: mean | — |
| `4` | 点群から取得_最頻値 | From point cloud: mode | — |
| `5` | 点群から取得_最低値 | From point cloud: minimum | — |
| `6` | 航空写真図化_最高高さ | Aerial photo mapping: maximum height | — |
| `7` | 建築確認申請書類等に記載された「建築物の高さ」 | "Building height" stated in building confirmation documents | — |
| `8` | 都市計画基礎調査（建物利用現況）の「高さ（m）」 | "Height (m)" in urban planning basic survey | — |
| `9` | 階高3m×都市計画基礎調査（建物利用現況）の「階数・地上（階）」による推定値 | Estimated as 3 m storey height x number of above-ground storeys | — |
| `10` | 図面から取得した高さ | Height obtained from drawings | — |
| `0` | 取得不可のため一律値（3m） | Uniform value (3 m) because height unavailable | — |

## 4. Public survey quality

### `PublicSurveyDataQualityAttribute_publicSurveySrcDesc.xml`

- **Attribute:** `uro:publicSurveySrcDescLod0`, `Lod1`, `Lod2`, `Lod3`, `Lod4` (`[0..*]`)
- **Parent:** `uro:PublicSurveyDataQualityAttribute`
- **Container:** `uro:bldgDataQualityAttribute/uro:publicSurveyDataQualityAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `001` | 現地測量の測量成果 | Field survey result | — |
| `002` | UAV写真測量の測量成果 | UAV photogrammetry result | — |
| `003` | 空中写真測量の測量成果 | Aerial photogrammetry result | — |
| `004` | 既成図数値化の測量成果 | Digitization of existing maps result | — |
| `005` | 修正測量の測量成果 | Revision survey result | — |
| `006` | 写真地図作成の測量成果 | Photomap creation result | — |
| `007` | 地図編集の測量成果 | Map editing result | — |
| `008` | 地上レーザ測量の測量成果 | Terrestrial laser scanning result | — |
| `009` | UAV写真点群測量の測量成果 | UAV photogrammetric point cloud survey result | — |
| `010` | UAVレーザ測量の測量成果 | UAV laser scanning result | — |
| `011` | 車載写真レーザ測量の測量成果 | Mobile mapping laser survey result | — |
| `012` | 航空レーザ測量の測量成果 | Airborne laser scanning result | — |
| `013` | 航空レーザ測深測量の測量成果 | Airborne laser bathymetric survey result | — |
| `014` | 路線測量の測量成果 | Route survey result | — |
| `015` | 河川測量の測量成果 | River survey result | — |
| `016` | 用地測量の測量成果 | Land acquisition survey result | — |
| `017` | その他の応用測量の測量成果 | Other applied survey result | — |
| `018` | LidarSLAM計測の測量成果 | LiDAR SLAM survey result | — |
| `019` | 高密度航空レーザ測量の測量成果 | High-density airborne laser scanning result | — |
| `020` | 写真点群測量の測量成果 | Photogrammetric point cloud survey result | — |
| `021` | 三次元数値図化の測量成果 | 3D digital mapping result | — |
| `022` | 基盤地図情報 | Fundamental geospatial data | — |
| `023` | 数値地形図データ | Digital topographic map data | — |

### `PublicSurveyDataQualityAttribute_srcScale.xml`

- **Attribute:** `uro:srcScaleLod0`, `Lod1`, `Lod2`, `Lod3`, `Lod4` (`[0..1]` each)
- **Parent:** `uro:PublicSurveyDataQualityAttribute`
- **Container:** `uro:bldgDataQualityAttribute/uro:publicSurveyDataQualityAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `0` | 地図情報レベル5000 | Map information level 5000 (1:5000) | — |
| `1` | 地図情報レベル2500 | Map information level 2500 (1:2500) | — |
| `2` | 地図情報レベル1000 | Map information level 1000 (1:1000) | — |
| `3` | 地図情報レベル500 | Map information level 500 (1:500) | — |
| `9` | 定義なし | Not defined | — |

### `PublicSurveyDataQualityAttribute_geometrySrcDesc.xml`

- **Attribute:** Not referenced by the i-UR 3.2 `PublicSurveyDataQualityAttributeType`
- **Parent:** —
- **Feature:** —
- **Scope:** Legacy / unreferenced
- **Source:** Hachioji 2025
- **Note:** Values are identical to `publicSurveySrcDesc`. This file appears to be legacy or an alternative codelist; i-UR 3.2 uses `srcScaleLodN` and `publicSurveySrcDescLodN`.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `001` | 現地測量の測量成果 | Field survey result | — |
| `002` | UAV写真測量の測量成果 | UAV photogrammetry result | — |
| `003` | 空中写真測量の測量成果 | Aerial photogrammetry result | — |
| `004` | 既成図数値化の測量成果 | Digitization of existing maps result | — |
| `005` | 修正測量の測量成果 | Revision survey result | — |
| `006` | 写真地図作成の測量成果 | Photomap creation result | — |
| `007` | 地図編集の測量成果 | Map editing result | — |
| `008` | 地上レーザ測量の測量成果 | Terrestrial laser scanning result | — |
| `009` | UAV写真点群測量の測量成果 | UAV photogrammetric point cloud survey result | — |
| `010` | UAVレーザ測量の測量成果 | UAV laser scanning result | — |
| `011` | 車載写真レーザ測量の測量成果 | Mobile mapping laser survey result | — |
| `012` | 航空レーザ測量の測量成果 | Airborne laser scanning result | — |
| `013` | 航空レーザ測深測量の測量成果 | Airborne laser bathymetric survey result | — |
| `014` | 路線測量の測量成果 | Route survey result | — |
| `015` | 河川測量の測量成果 | River survey result | — |
| `016` | 用地測量の測量成果 | Land acquisition survey result | — |
| `017` | その他の応用測量の測量成果 | Other applied survey result | — |
| `018` | LidarSLAM計測の測量成果 | LiDAR SLAM survey result | — |
| `019` | 高密度航空レーザ測量の測量成果 | High-density airborne laser scanning result | — |
| `020` | 写真点群測量の測量成果 | Photogrammetric point cloud survey result | — |
| `021` | 三次元数値図化の測量成果 | 3D digital mapping result | — |
| `022` | 基盤地図情報 | Fundamental geospatial data | — |
| `023` | 数値地形図データ | Digital topographic map data | — |

## 5. Disaster risk

### `RiverFloodingRiskAttribute_rank.xml`

- **Attribute:** `uro:rank` (`[0..1]`)
- **Parent:** `uro:RiverFloodingRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 0.5m未満 | Less than 0.5 m | — |
| `2` | 0.5m以上3m未満 | 0.5 m to less than 3 m | — |
| `3` | 3m以上5m未満 | 3 m to less than 5 m | — |
| `4` | 5m以上10m未満 | 5 m to less than 10 m | — |
| `5` | 10m以上20m未満 | 10 m to less than 20 m | — |
| `6` | 20m以上 | 20 m or more | — |

### `TsunamiRiskAttribute_rank.xml`

- **Attribute:** `uro:rank` (`[0..1]`)
- **Parent:** `uro:TsunamiRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 0.5m未満 | Less than 0.5 m | — |
| `2` | 0.5m以上3m未満 | 0.5 m to less than 3 m | — |
| `3` | 3m以上5m未満 | 3 m to less than 5 m | — |
| `4` | 5m以上10m未満 | 5 m to less than 10 m | — |
| `5` | 10m以上20m未満 | 10 m to less than 20 m | — |
| `6` | 20m以上 | 20 m or more | — |

### `TsunamiRiskAttribute_rankOrg.xml`

- **Attribute:** `uro:rankOrg` (`[0..1]`)
- **Parent:** `uro:TsunamiRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard (legacy rank list)
- **Source:** Hachioji 2025
- **Note:** Older/organizational rank list, distinct from `uro:rank`.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 0.3ｍ未満 | Less than 0.3 m | — |
| `2` | 0.3ｍ以上1m未満 | 0.3 m to less than 1 m | — |
| `3` | 1m以上2m未満 | 1 m to less than 2 m | — |
| `4` | 2m以上5m未満 | 2 m to less than 5 m | — |
| `5` | 5m以上10m未満 | 5 m to less than 10 m | — |
| `6` | 10m以上20m未満 | 10 m to less than 20 m | — |
| `7` | 20m以上 | 20 m or more | — |

### `HighTideRiskAttribute_rank.xml`

- **Attribute:** `uro:rank` (`[0..1]`)
- **Parent:** `uro:HighTideRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 0.5m未満 | Less than 0.5 m | — |
| `2` | 0.5m以上3m未満 | 0.5 m to less than 3 m | — |
| `3` | 3m以上5m未満 | 3 m to less than 5 m | — |
| `4` | 5m以上10m未満 | 5 m to less than 10 m | — |
| `5` | 10m以上20m未満 | 10 m to less than 20 m | — |
| `6` | 20m以上 | 20 m or more | — |

### `InlandFloodingRiskAttribute_rank.xml`

- **Attribute:** `uro:rank` (`[0..1]`)
- **Parent:** `uro:InlandFloodingRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 0.5m未満 | Less than 0.5 m | — |
| `2` | 0.5m以上3m未満 | 0.5 m to less than 3 m | — |
| `3` | 3m以上5m未満 | 3 m to less than 5 m | — |
| `4` | 5m以上10m未満 | 5 m to less than 10 m | — |
| `5` | 10m以上20m未満 | 10 m to less than 20 m | — |
| `6` | 20m以上 | 20 m or more | — |

### `ReservoirFloodingRiskAttribute_rank.xml`

- **Attribute:** `uro:rank` (`[0..1]`)
- **Parent:** `uro:ReservoirFloodingRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 0.5m未満 | Less than 0.5 m | — |
| `2` | 0.5m以上1m未満 | 0.5 m to less than 1 m | — |
| `3` | 1m以上2m未満 | 1 m to less than 2 m | — |
| `4` | 2m以上3m未満 | 2 m to less than 3 m | — |
| `5` | 3m以上5m未満 | 3 m to less than 5 m | — |
| `6` | 5m以上 | 5 m or more | — |

### `RiverFloodingRiskAttribute_description.xml`

- **Attribute:** `uro:description` (`[1..1]`)
- **Parent:** `uro:RiverFloodingRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** Dataset-specific
- **Source:** Hachioji 2025
- **Note:** River and basin names are specific to this dataset.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 利根川水系利根川 | Tone River system: Tone River | — |
| `2` | 利根川水系江戸川 | Tone River system: Edo River | — |
| `3` | 利根川水系中川 | Tone River system: Naka River | — |
| `4` | 利根川水系綾瀬川 | Tone River system: Ayase River | — |
| `5` | 荒川水系荒川 | Ara River system: Ara River | — |
| `6` | 荒川水系入間川 | Ara River system: Iruma River | — |
| `7` | 多摩川水系多摩川・浅川・大栗川 | Tama River system: Tama, Asa, and Okuri rivers | — |
| `8` | 神田川流域 | Kanda River basin | — |
| `10` | 隅田川・新河岸川流域 | Sumida and Shingashi river basins | — |
| `11` | 石神井川・白子川流域 | Shakujii and Shirako river basins | — |
| `14` | 城南地区河川流域 | Jonan area river basin | — |
| `16` | 江東内部河川流域 | Koto internal river basin | — |
| `17` | 野川・仙川・入間川・谷沢川・丸子川流域 | Nogawa, Sengawa, Iruma, Yawata, and Maruko river basins | — |
| `19` | 黒目川・落合川・柳瀬川・空堀川・奈良橋川流域 | Kurome, Ochiai, Yanase, Karabori, and Narahashi river basins | — |
| `20` | 残堀川流域 | Zabori River basin | — |
| `21` | 境川流域 | Sakai River basin | — |
| `23` | 中川・綾瀬川圏域 | Naka and Ayase river area | — |
| `24` | 鶴見川流域 | Tsurumi River basin | — |
| `26` | 浅川圏域・大栗川・三沢川流域 | Asa river area; Okuri and Misawa river basins | — |
| `27` | 霞川・多摩川上流圏域 | Kasumi River and upper Tama River area | — |
| `28` | 秋川・平井川流域 | Akigawa and Hirai river basins | — |
| `31` | 荒川水系神田川流域 | Ara River system: Kanda River basin | — |
| `32` | 荒川水系隅田川・新河岸川 | Ara River system: Sumida and Shingashi rivers | — |
| `33` | 荒川水系石神井川・白子川 | Ara River system: Shakujii and Shirako rivers | — |
| `34` | 古川水系渋谷川・古川・目黒川水系目黒川・呑川水系呑川・立会川水系立会川・内川水系内川 | Furukawa system: Shibuya/Furukawa; Meguro system: Meguro; Nomi system: Nomi; Tachiai system: Tachiai; Uchikawa system: Uchikawa | — |
| `35` | 多摩川水系野川・仙川・入間川・谷沢川・丸子川 | Tama River system: Nogawa, Sengawa, Iruma, Yawata, and Maruko rivers | — |
| `36` | 荒川水系黒目川・落合川・柳瀬川・空堀川・奈良橋川 | Ara River system: Kurome, Ochiai, Yanase, Karabori, and Narahashi rivers | — |
| `37` | 多摩川水系残堀川 | Tama River system: Zabori River | — |
| `38` | 境川水系境川 | Sakai River system: Sakai River | — |
| `39` | 利根川水系中川・綾瀬川・新中川・旧江戸川・毛長川・大場川・伝右川・垳川・新川 | Tone River system: Naka, Ayase, Shin-Naka, Old Edo, Kegawa, Oba, Den'u, Kakei, and Shinkawa rivers | — |
| `40` | 鶴見川水系鶴見川・真光寺川・恩田川 | Tsurumi River system: Tsurumi, Shinkoji, and Onda rivers | — |
| `41` | 多摩川水系浅川・醍醐川・山入川・小津川・城山川・大沢川・御霊谷川・南浅川・案内川・川口川・山田川・湯殿川・兵衛川・谷地川・程久保川・大栗川・大田川・乞田川・三沢川 | Tama River system: Asa, Daigo, Yamairi, Ozu, Joyama, Osawa, Goreidani, Minami-Asa, Annai, Kawaguchi, Yamada, Yudono, Hyoe, Yachigawa, Hodokubo, Okuri, Ota, Kotta, and Misawa rivers | — |
| `42` | 荒川水系霞川・成木川・黒沢川・直竹川・北小曽木川・多摩川水系多摩川（上流）・日原川・鳶巣川・大荷田川 | Ara River system: Kasumi, Nariki, Kurosawa, Naotake, Kita-Kosogi; Tama River system: upper Tama, Hihara, Tobusu, and Onita rivers | — |
| `43` | 多摩川水系秋川・北秋川・養沢川・平井川・氷沢川・鯉川・玉の内川・北大久野川 | Tama River system: Akigawa, Kita-Akigawa, Yozawa, Hirai, Hizawa, Koi, Tamanouchi, and Kita-Okuno rivers | — |

### `TsunamiRiskAttribute_description.xml`

- **Attribute:** `uro:description` (`[1..1]`)
- **Parent:** `uro:TsunamiRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** Dataset-specific
- **Source:** Hachioji 2025
- **Note:** Tsunami scenario names are specific to this dataset.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 大正関東地震（島しょ部） | 1923 Great Kanto Earthquake (island area) | — |
| `2` | 南海トラフケース１（島しょ部） | Nankai Trough Case 1 (island area) | — |
| `3` | 南海トラフケース２（島しょ部） | Nankai Trough Case 2 (island area) | — |
| `4` | 南海トラフケース５（島しょ部） | Nankai Trough Case 5 (island area) | — |
| `5` | 南海トラフケース６（島しょ部） | Nankai Trough Case 6 (island area) | — |
| `6` | 南海トラフケース８（島しょ部） | Nankai Trough Case 8 (island area) | — |

### `HighTideRiskAttribute_description.xml`

- **Attribute:** `uro:description` (`[1..1]`)
- **Parent:** `uro:HighTideRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** Dataset-specific
- **Source:** Hachioji 2025
- **Note:** Storm-surge scenario name is specific to this dataset.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `2` | 東京都高潮浸水想定区域図（令和6年12月19日） | Tokyo Metropolis storm surge inundation assumption area map (December 19, 2024) | — |

### `LandSlideRiskAttribute_description.xml`

- **Attribute:** `uro:description` (`[1..1]`)
- **Parent:** `uro:LandSlideRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 急傾斜地の崩落 | Steep-slope collapse | — |
| `2` | 土石流 | Debris flow | — |
| `3` | 地すべり | Landslide | — |

### `LandSlideRiskAttribute_areaType.xml`

- **Attribute:** `uro:areaType` (`[1..1]`)
- **Parent:** `uro:LandSlideRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 土砂災害警戒区域（指定済） | Sediment disaster warning area (designated) | — |
| `2` | 土砂災害特別警戒区域（指定済） | Sediment disaster special warning area (designated) | — |
| `3` | 土砂災害警戒区域（指定前） | Sediment disaster warning area (not yet designated) | — |
| `4` | 土砂災害特別警戒区域（指定前） | Sediment disaster special warning area (not yet designated) | — |

### `RiverFloodingRiskAttribute_adminType.xml`

- **Attribute:** `uro:adminType` (`[1..1]`)
- **Parent:** `uro:RiverFloodingRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | 国 | National government | — |
| `2` | 都道府県 | Prefecture | — |

### `RiverFloodingRiskAttribute_scale.xml`

- **Attribute:** `uro:scale` (`[1..1]`)
- **Parent:** `uro:RiverFloodingRiskAttribute`
- **Container:** `uro:bldgDisasterRiskAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `1` | L1（計画規模） | L1 (planned scale) | — |
| `2` | L2（想定最大規模） | L2 (maximum assumed scale) | — |

## 6. KeyValuePair

### `KeyValuePairAttribute_key.xml`

- **Attribute:** `uro:key` (`[1..1]`)
- **Parent:** `uro:KeyValuePairAttribute`
- **Container:** `uro:bldgKeyValuePairAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** City-specific
- **Source:** Hachioji 2025
- **Note:** Key meanings are city-specific. The same key number can mean something different in another dataset; compare Sapporo `key100`.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `2` | LOD1の立ち上げに使用する建築物の高さ | Building height used for LOD1 extrusion | — |
| `3` | 建物利用現況（大分類） | Building use status (major category) | — |
| `4` | 建物利用現況（大分類2） | Building use status (major category 2) | — |
| `5` | 建物利用現況（中分類） | Building use status (medium category) | — |
| `6` | 建物利用現況（小分類） | Building use status (minor category) | — |
| `7` | 建物利用現況（詳細分類） | Building use status (detailed category) | — |
| `8` | 建物利用現況（詳細分類2） | Building use status (detailed category 2) | — |
| `9` | 建物利用現況（詳細分類3） | Building use status (detailed category 3) | — |
| `10` | 構造 | Structure | — |
| `100` | 建物構造コード | Building structure code | — |
| `101` | 延べ面積換算コード | Total floor area conversion code | — |
| `102` | 変化フラグ | Change flag | — |
| `103` | 過年度修正フラグ | Past-year correction flag | — |
| `104` | 調整フラグ | Adjustment flag | — |
| `105` | 高度地区 | Height district | — |
| `106` | 防火及び準防火地域 | Fire prevention and quasi-fire prevention district | — |
| `107` | 修正フラグ | Correction flag | — |
| `999` | 不明 | Unknown | — |

### `KeyValuePairAttribute_key100.xml`

- **Attribute:** `uro:codeValue` (`[1..1]`)
- **Parent:** `uro:KeyValuePairAttribute`
- **Container:** `uro:bldgKeyValuePairAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** City-specific example
- **Source:** Hachioji 2025
- **Note:** One example key-specific codelist. Hachioji has `key100`–`key107`; these are city-specific. Sapporo `key100` means main/auxiliary building, not building structure.

| Code | Japanese | English | Notes |
|---|---|---|---|
| `11` | 耐火構造 | Fireproof structure | — |
| `12` | 準防火造 | Semi-fireproof structure | — |
| `21` | 防火造 | Fire-resistant structure | — |
| `22` | 木造 | Wooden structure | — |
| `0` | 調査時不明 | Unknown at survey time | — |
| `99` | 不明 | Unknown | — |

## 7. Facility type

### `FacilityTypeAttribute_class.xml`

- **Attribute:** `uro:class` (`[0..1]`)
- **Parent:** `uro:FacilityTypeAttribute`
- **Container:** `uro:bldgFacilityTypeAttribute`
- **Feature:** `bldg:Building` / `bldg:BuildingPart`
- **Scope:** National / standard
- **Source:** Hachioji 2025

| Code | Japanese | English | Notes |
|---|---|---|---|
| `01` | 河川管理施設 | River management facility | — |
| `02` | 砂防施設 | Sabo (erosion control) facility | — |
| `03` | 道路施設 | Road facility | — |
| `04` | 鉄道施設 | Railway facility | — |
| `05` | 港湾施設 | Port facility | — |
| `06` | 漁港施設 | Fishing port facility | — |
| `90` | 地下埋設物 | Underground buried object | — |
| `07` | 公園施設 | Park facility | — |

## 8. Missing / unmapped codelists

These city-specific codelists are referenced by the i-UR building schema but were not present in the local city packages. No translations are invented for them.

| Expected codelist | Attribute | Parent attribute | Status |
|---|---|---|---|
| `BuildingDetailAttribute_majorUsage.xml` | `uro:majorUsage` | `uro:BuildingDetailAttribute` | City-specific; not present in the local packages. |
| `BuildingDetailAttribute_majorUsage2.xml` | `uro:majorUsage2` | `uro:BuildingDetailAttribute` | City-specific; not present in the local packages. |
| `BuildingDetailAttribute_groundFloorUsage.xml` | `uro:groundFloorUsage` | `uro:BuildingDetailAttribute` | City-specific; not present in the local packages. |
| `BuildingDetailAttribute_secondFloorUsage.xml` | `uro:secondFloorUsage` | `uro:BuildingDetailAttribute` | City-specific; not present in the local packages. |
| `BuildingDetailAttribute_thirdFloorUsage.xml` | `uro:thirdFloorUsage` | `uro:BuildingDetailAttribute` | City-specific; not present in the local packages. |
| `BuildingDetailAttribute_basementFloorUsage.xml` | `uro:basementUsage` | `uro:BuildingDetailAttribute` | City-specific; not present in the local packages. |
| `BuildingDetailAttribute_basementFirstUsage.xml` | `uro:basementFirstUsage` | `uro:BuildingDetailAttribute` | City-specific; not present in the local packages. |
| `BuildingDetailAttribute_basementSecondUsage.xml` | `uro:basementSecondUsage` | `uro:BuildingDetailAttribute` | City-specific; not present in the local packages. |

## 9. Source notes

- Hachioji 2025: `/mnt/c/Users/Kelly/Documents/Geomatics/MSc_Thesis/PLATEAU_data_zips/hachioji/codelists/`
- Matsuyama 2020: `/mnt/c/Users/Kelly/Documents/Geomatics/MSc_Thesis/PLATEAU_data_zips/38201_matsuyama-shi_city_2020_citygml_7_op.zip` → `codelists/`
- Sapporo 2020 was used only as a cross-check for the city-specific nature of `KeyValuePairAttribute_key100.xml`.
- `Common_localPublicAuthorities.xml` is national but very large (2,014 entries); the table above is a 20-row structural example.
