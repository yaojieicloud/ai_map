# StdfMetadataCollectionGetPropertyT Method

| StdfMetadataCollectionGetPropertyT Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the value of a metadata property.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public T GetProperty<T>( string name )
```

##### Parameters
nameType:SystemStringThe name of the property.
##### Type Parameters
TThe runtime value type of the property.
##### Return Value
Type:TThe value of the metadata property.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the metadata property is not defined. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfMetadataCollection Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)