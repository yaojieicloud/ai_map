# SbdfMetadataCollectionTryGetProperty Method (String, SbdfMetadataProperty)

| SbdfMetadataCollectionTryGetProperty Method (String, SbdfMetadataProperty) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Looks up a metadata property by name.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool TryGetProperty( string name, out SbdfMetadataProperty property )
```

##### Parameters
nameType:SystemStringThe name of the property.propertyType:[Spotfire.Dxp.Data.Formats.SbdfSbdfMetadataProperty](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataProperty.md)The metadata property.
##### Return Value
Type:BooleanTrue if the name was found; otherwise, false.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SbdfMetadataCollection Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md)TryGetProperty Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)