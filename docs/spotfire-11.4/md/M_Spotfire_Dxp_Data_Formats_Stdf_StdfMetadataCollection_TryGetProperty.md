# StdfMetadataCollectionTryGetProperty Method (String, StdfMetadataProperty)

| StdfMetadataCollectionTryGetProperty Method (String, StdfMetadataProperty) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Looks up a metadata property by name.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetProperty( string name, out StdfMetadataProperty property )
```

##### Parameters
nameType:SystemStringThe name of the property.propertyType:[Spotfire.Dxp.Data.Formats.StdfStdfMetadataProperty](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataProperty.md)The metadata property.
##### Return Value
Type:BooleanTrue if the name was found; otherwise, false.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfMetadataCollection Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md)TryGetProperty Overload[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)