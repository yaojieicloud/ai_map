# StdfMetadataCollectionGetPropertyT Method

| StdfMetadataCollectionGetPropertyT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the value of a metadata property.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfMetadataCollection Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)