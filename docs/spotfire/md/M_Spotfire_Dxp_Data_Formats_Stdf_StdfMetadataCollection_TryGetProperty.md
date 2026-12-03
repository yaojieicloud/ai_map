# StdfMetadataCollectionTryGetProperty Method (String, StdfMetadataProperty)

| StdfMetadataCollectionTryGetProperty Method (String, StdfMetadataProperty) | Spotfire 15.1 API Reference |
| --- | --- |
Looks up a metadata property by name.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfMetadataCollection Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md)TryGetProperty Overload[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)