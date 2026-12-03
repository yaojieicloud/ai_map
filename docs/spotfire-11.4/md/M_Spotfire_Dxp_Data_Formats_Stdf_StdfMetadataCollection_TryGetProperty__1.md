# StdfMetadataCollectionTryGetPropertyT Method (String, T)

| StdfMetadataCollectionTryGetPropertyT Method (String, T) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the value of a metadata property.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfMetadataCollection Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md)TryGetProperty Overload[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)