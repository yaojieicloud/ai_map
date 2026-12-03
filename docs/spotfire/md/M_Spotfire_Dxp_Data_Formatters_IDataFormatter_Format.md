# IDataFormatterFormat Method

| IDataFormatterFormat Method | Spotfire 15.1 API Reference |
| --- | --- |
Converts an object to a string representation.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
string Format( Object obj )
```

##### Parameters
objType:SystemObjectThe object to convert.
##### Return Value
Type:StringA string representation.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidCastException | Ifobjhas the wrong type. |
| ArgumentNullException | Ifobjis the null reference. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IDataFormatter Interface](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)