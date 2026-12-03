# StdfMetadataCollectionTryGetPropertyT Method (String, T)

| StdfMetadataCollectionTryGetPropertyT Method (String, T) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the value of a metadata property.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[StdfMetadataCollection Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md)TryGetProperty Overload[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)