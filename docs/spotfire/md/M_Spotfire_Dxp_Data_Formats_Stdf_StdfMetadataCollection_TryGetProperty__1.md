# StdfMetadataCollectionTryGetPropertyT Method (String, T)

| StdfMetadataCollectionTryGetPropertyT Method (String, T) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the value of a metadata property.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetProperty<T>( string name, out T value )
```

##### Parameters
nameType:SystemStringThe name of the property.valueType:TThe value of the property if found; otherwise, null.
##### Type Parameters
TThe runtime value type of the property.
##### Return Value
Type:BooleanTrue if the name was found; otherwise, false.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidCastException | if the property exists but has the wrong type. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfMetadataCollection Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md)TryGetProperty Overload[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)